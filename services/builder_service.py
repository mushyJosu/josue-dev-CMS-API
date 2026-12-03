import os
import uuid
import asyncio
import zipfile
from datetime import datetime, timezone
from schemas import BuildRequest
from repository.disk_manager import BuildDiskRepository

is_building = False

class BuilderService:
    def __init__(self):
        self.repo = BuildDiskRepository()

    async def generate_site(self, data: BuildRequest) -> dict:
        global is_building
        if is_building:
            raise PermissionError("Ya hay un build en marcha")

        if not data.landing and not data.posts:
            raise ValueError("No se recibió ni landing ni posts. El sitio estaría vacío.")

        slugs = [p.slug for p in data.posts]
        if len(slugs) != len(set(slugs)):
            raise ValueError("Hay posts con slugs repetidos")

        try:
            is_building = True
            build_id = f"build-{uuid.uuid4().hex[:8]}"
            build_dir = self.repo.create_build_folder(build_id)

            await asyncio.sleep(1)

            pages_count = 1
            if data.posts:
                pages_count += 1 + len(data.posts)

            title = data.landing.headline if data.landing else "Josue Dev"
            summary = data.landing.summary if data.landing and data.landing.summary else ""
            sections_html = ""
            if data.landing:
                for s in sorted(data.landing.sections, key=lambda x: x.order):
                    sections_html += f"<section><h2>{s.title}</h2><p>{s.content}</p></section>"
            posts_html = "".join([f"<li><h3>{p.title}</h3><p>{p.slug}</p></li>" for p in data.posts])
            html = f"""<!doctype html><html lang='es'><head><meta charset='utf-8'><title>{title} - Preview</title></head>
<body><main><h1>{title}</h1><p>{summary}</p>{sections_html}<h2>Posts</h2><ul>{posts_html or '<li>Sin posts</li>'}</ul>
<footer>Build: {build_id}</footer></main></body></html>"""
            with open(f"{build_dir}/index.html", "w", encoding="utf-8") as f:
                f.write(html)

            # create/update zip for archive
            zip_path = f"workspace/builds/{build_id}.zip"
            with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
                for root, _, files in os.walk(build_dir):
                    for name in files:
                        full = os.path.join(root, name)
                        arc = os.path.relpath(full, build_dir)
                        zf.write(full, arc)

            self.repo.cleanup_old_builds(data.blog_id)
            base_url = os.getenv("PUBLIC_BASE_URL", "http://localhost:8003").rstrip("/")
            return {
                "build_id": build_id,
                "blog_id": data.blog_id,
                "built_at": datetime.now(timezone.utc),
                "pages_count": pages_count,
                "preview_url": f"{base_url}/api/v1/builds/{build_id}/"
            }
        except Exception as e:
            raise RuntimeError(f"Error al ejecutar build: {str(e)}")
        finally:
            is_building = False

    def get_archive_path(self, build_id: str) -> str:
        if not self.repo.check_if_exists(build_id):
            raise KeyError("El build no existe o ya fue eliminado")
        zip_path = f"workspace/builds/{build_id}.zip"
        if not os.path.exists(zip_path):
            build_dir = f"workspace/builds/{build_id}"
            with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
                for root, _, files in os.walk(build_dir):
                    for name in files:
                        full = os.path.join(root, name)
                        arc = os.path.relpath(full, build_dir)
                        zf.write(full, arc)
        return zip_path
