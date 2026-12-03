import { renderMarkdown } from './markdown';

export type TocItem = { id: string; text: string; level: 2 | 3 };

function decodeEntities(text: string): string {
  return text
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#(?:39|x27);/g, "'")
    .replace(/&nbsp;/g, ' ');
}

function slugify(text: string): string {
  return (
    text
      .normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '')
      .toLowerCase()
      .replace(/[^a-z0-9]+/g, '-')
      .replace(/^-+|-+$/g, '')
      .slice(0, 60) || 'seccion'
  );
}

export function renderMarkdownWithToc(md: string): { html: string; toc: TocItem[] } {
  const rendered = renderMarkdown(md);
  const toc: TocItem[] = [];
  const used = new Map<string, number>();

  const html = rendered.replace(/<h([23])>([\s\S]*?)<\/h\1>/gi, (match, level, inner) => {
    const text = decodeEntities(String(inner).replace(/<[^>]+>/g, '')).trim();
    if (!text) return match;
    const base = slugify(text);
    const count = used.get(base) || 0;
    used.set(base, count + 1);
    const id = count === 0 ? base : `${base}-${count + 1}`;
    toc.push({ id, text, level: Number(level) as 2 | 3 });
    return `<h${level} id="${id}">${inner}</h${level}>`;
  });

  return { html, toc };
}
