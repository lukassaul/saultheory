import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {parsePost,loadPosts,combinePosts} from './posts.mjs';

const template=fs.readFileSync(new URL('../templates/new-article.md',import.meta.url),'utf8');

test('template stays unpublished until draft is false',()=>{
  assert.equal(parsePost(template,'2026-12-20-example.md'),null);
});

test('inline, display, aligned and bracket-style math render as HTML and MathML',()=>{
  const post=parsePost(template.replace('draft: true','draft: false'),'2026-12-20-example.md');
  assert.equal(post.path,'/2026/12/20/example/');
  assert.equal(post.date,'2026-12-20');
  assert.equal((post.html.match(/class="katex"/g)||[]).length,5);
  assert.equal((post.html.match(/class="katex-display"/g)||[]).length,3);
  assert.equal((post.html.match(/<math\b/g)||[]).length,5);
  assert.ok(post.html.includes('<table>'));
  assert.ok(post.html.includes('<pre><code class="language-python">'));
  assert.ok(post.html.includes('$10'));
  assert.ok(!post.html.includes('katex-error'));
});

test('explicit slug, local image and link paths are supported',()=>{
  const text=template.replace('draft: true','draft: false').replace('# slug: your-article-title','slug: permanent-slug').replace('# image:','image:').replace('<!-- ![Description of the figure](/assets/posts/your-article-title/figure.png) -->','![Description of the figure](/assets/posts/your-article-title/figure.png)');
  const post=parsePost(text,'2026-12-20-example.md');
  assert.equal(post.path,'/2026/12/20/permanent-slug/');
  assert.equal(post.image,'/assets/posts/your-article-title/figure.png');
  assert.match(post.html,/<img src="\/assets\/posts\/your-article-title\/figure.png"/);
});

test('date and permalink validation, ordering, and duplicate protection',()=>{
  assert.throws(()=>parsePost(template.replace('draft: true','draft: false').replace('2026-12-20','2026-02-31'),'example.md'),/valid YYYY-MM-DD/);
  const post=parsePost(template.replace('draft: true','draft: false'),'example.md');
  const archive={date:'2025-01-02',path:'/2025/01/02/archived/'};
  assert.deepEqual(combinePosts([archive],[post]),[post,archive]);
  assert.throws(()=>combinePosts([post],[post]),/Duplicate article URL/);
});

test('only published Markdown posts are loaded; README ignored',()=>{
  const dir=fs.mkdtempSync(path.join(process.cwd(),'post-test-'));
  try{
    fs.writeFileSync(path.join(dir,'README.md'),'instructions');
    fs.writeFileSync(path.join(dir,'draft.md'),template);
    fs.writeFileSync(path.join(dir,'published.md'),template.replace('draft: true','draft: false'));
    assert.equal(loadPosts(dir).length,1);
  }finally{fs.rmSync(dir,{recursive:true,force:true});}
});

test('invalid LaTeX reports its article filename instead of silently publishing',()=>{
  const text=template.replace('draft: true','draft: false').replace('E=mc^2',String.raw`\unknowncommand{E}`);
  assert.throws(()=>parsePost(text,'bad-math.md'),/bad-math.md: invalid LaTeX/);
});
