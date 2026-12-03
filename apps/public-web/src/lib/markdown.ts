import { marked } from 'marked';
import sanitizeHtml from 'sanitize-html';

marked.setOptions({ gfm: true, breaks: true });

const allowedTags = [
  ...sanitizeHtml.defaults.allowedTags,
  'img','h1','h2','h3','h4','pre','code','span','div','p','br','hr','table','thead','tbody','tr','th','td','blockquote','ul','ol','li','strong','em','a','del'
];
const allowedAttributes: sanitizeHtml.IOptions['allowedAttributes'] = {
  ...sanitizeHtml.defaults.allowedAttributes,
  a: ['href','name','target','rel'],
  img: ['src','alt','title','loading'],
  code: ['class'],
  pre: ['class'],
  span: ['class'],
  div: ['class'],
  th: ['align'], td: ['align'],
};

export function renderMarkdown(md: string): string {
  const raw = marked.parse(md || '', { async: false }) as string;
  return sanitizeHtml(raw, {
    allowedTags,
    allowedAttributes,
    allowedSchemes: ['http','https','mailto'],
    transformTags: {
      a: (tagName, attribs) => ({
        tagName,
        attribs: { ...attribs, rel: 'noopener noreferrer', target: attribs.href?.startsWith('http') ? '_blank' : attribs.target || '' }
      })
    }
  });
}

export function stripMarkdown(md: string): string {
  return (md || '')
    .replace(/```[\s\S]*?```/g, ' ')
    .replace(/`[^`]*`/g, ' ')
    .replace(/!\[[^\]]*\]\([^\)]*\)/g, ' ')
    .replace(/\[([^\]]+)\]\([^\)]*\)/g, '$1')
    .replace(/[#>*_~\-]+/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}
