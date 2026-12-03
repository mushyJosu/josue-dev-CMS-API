import os
import shutil
from datetime import datetime, timezone
import uuid

WORKSPACE_DIR = "workspace/builds"

class BuildDiskRepository:
    def __init__(self):
        self.max_builds = 5 # Según invariante 7

    def create_build_folder(self, build_id: str) -> str:
        build_dir = os.path.join(WORKSPACE_DIR, build_id)
        os.makedirs(build_dir, exist_ok=True)
        return build_dir

    def cleanup_old_builds(self, blog_id: int):
        # Lógica simulada para borrar builds antiguos si superan MAX_BUILDS (Invariante 7)
        pass

    def check_if_exists(self, build_id: str) -> bool:
        return os.path.exists(os.path.join(WORKSPACE_DIR, build_id))
