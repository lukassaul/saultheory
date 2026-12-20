import fs from 'node:fs';
import path from 'node:path';
import MarkdownIt from 'markdown-it';
import texmath from 'markdown-it-texmath';
import katex from 'katex';
import {parse as parseYaml} from 'yaml';

// Raw HTML is enabled for trusted repository authors to embed video,
// figures and other content. Math is rendered at build time (no CDN).
const markdown = new MarkdownIt({html:true,linkify:true,typographer:false})
  .use(texmath, {
    engine:katex,
    delimiters:['dollars','brackets','beg_end'],
    katexOptions:{output:'htmlAndMathml',trust:false,throwOnError:false}
  });

export function parsePost(text, filename) {
  const match=text.replace(/^\uFEFF/,'').match(/^---[ \t]*\r?\n([\s\S]*?)\r?\n---[ \t]*(?:\r?\n|$)([\s\S]*)$/);
  if (!match) throw new Error(filename+': missing YAML front matter (---)');
  const meta=parseYaml(match[1]);
  if (!meta || typeof meta!=='object' || Array.isArray(meta)) throw new Error(filename+': invalid front matter');
  if (meta.draft===true) return null;
  if (meta.draft!==undefined && typeof meta.draft!=='boolean') throw new Error(filename+': draft must be true or false');
  const required=key=>{
    if (typeof meta[key]!=='string'||!meta[key].trim()) throw new Error(filename+': missing '+key);
    return meta[key].trim();
  };
  const title=required('title'), date=required('date'), description=required('description');
  if (!/^\d{4}-\d{2}-\d{2}$/.test(date) || !Number.isFinite(Date.parse(date)) ||
      new Date(date+'T00:00:00Z').toISOString().slice(0,10)!==date)
    throw new Error(filename+': date must be a valid YYYY-MM-DD');
  const stem=path.basename(filename).replace(/\.md$/i,'').replace(/^\d{4}-\d{2}-\d{2}-/,'');
  const slug=meta.slug===undefined?stem:required('slug');
  if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(slug)) throw new Error(filename+': use lowercase letters, digits and hyphens in the filename or slug');
  const image=meta.image===undefined||meta.image===null||meta.image===''?null:required('image');
  if (image && !/^https:\/\/[^\s]+$/.test(image) && !/^\/assets\/(?!\/)[^\s]+$/.test(image))
    throw new Error(filename+': image must be an HTTPS URL or /assets/... path');
  if (!match[2].trim()) throw new Error(filename+': article body is empty');
  const env={};
  const tokens=markdown.parse(match[2],env);
  function validateMath(list) {
    for(const t of list){
      if(t.type.startsWith('math_')){
        try { katex.renderToString(t.content,{throwOnError:true,trust:false,displayMode:t.block}); }
        catch(err){ throw new Error(filename+': invalid LaTeX: '+err.message); }
      }
      if(t.children)validateMath(t.children);
    }
  }
  validateMath(tokens);
  const html=markdown.renderer.render(tokens,markdown.options,env);
  return {id:'markdown:'+slug,date,path:'/'+date.replaceAll('-','/')+'/'+slug+'/',title,description,image,html,source:'markdown'};
}

export function loadPosts(directory) {
  if (!fs.existsSync(directory)) return [];
  return fs.readdirSync(directory,{withFileTypes:true})
    .filter(f=>f.isFile() && /\.md$/i.test(f.name) && !/^readme\.md$/i.test(f.name))
    .sort((a,b)=>a.name.localeCompare(b.name))
    .map(f=>parsePost(fs.readFileSync(path.join(directory,f.name),'utf8'),f.name))
    .filter(Boolean);
}

export function combinePosts(archive,markdownPosts) {
  const merged=[...archive,...markdownPosts];
  const seen=new Set();
  for (const p of merged) {
    if (seen.has(p.path)) throw new Error('Duplicate article URL: '+p.path);
    seen.add(p.path);
  }
  return merged.sort((a,b)=>b.date.localeCompare(a.date)||b.path.localeCompare(a.path));
}
