import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';
import { CATEGORIES, AUTHORS } from '../site.config.mjs';

const categoryKeys = Object.keys(CATEGORIES) as [string, ...string[]];
const authorKeys = Object.keys(AUTHORS) as [string, ...string[]];

// 每篇文章 = src/content/posts/<slug>.md，檔名就係網址：/<slug>/
const posts = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/posts' }),
  schema: z.object({
    title: z.string().min(8),
    description: z.string().min(30).max(200),
    date: z.coerce.date(),
    updated: z.coerce.date().optional(),
    category: z.enum(categoryKeys),
    tags: z.array(z.string()).default([]),
    cover: z.string().startsWith('/images/'),
    coverAlt: z.string().min(4),
    // 圖片來源（例如 Unsplash 相片頁網址）；有 coverCredit 就會喺封面下顯示
    coverCredit: z.string().optional(),
    coverCreditUrl: z.string().url().optional(),
    author: z.enum(authorKeys).default('editor'),
    draft: z.boolean().default(false),
    // 「30秒重點」：3–4 點，可用 **粗體** 標關鍵數字（文章頂 fact sheet）
    takeaways: z.array(z.string().min(8)).min(3).max(4).optional(),
    // 「更新紀錄」：文末顯示，每次改內容加一行
    changelog: z.array(z.object({ date: z.coerce.date(), note: z.string() })).optional(),
    // FAQ 會同時輸出 FAQPage JSON-LD（選填）
    faq: z.array(z.object({ q: z.string(), a: z.string() })).optional(),
  }),
});

export const collections = { posts };
