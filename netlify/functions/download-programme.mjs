import { randomUUID } from 'node:crypto';
import { getStore } from '@netlify/blobs';

export const config = {path: '/download-programme'};

export default async function download(request, context) {
  if (!['GET', 'HEAD'].includes(request.method)) return new Response(null, {status: 405, headers: {Allow: 'GET, HEAD'}});
  if (request.method === 'GET') {
    const date = new Date().toISOString().slice(0, 10);
    context.waitUntil(Promise.resolve().then(() => getStore('template-downloads').set(date + '/' + randomUUID(), '1'))
      .catch(() => console.warn('Could not record a template download request.')));
  }
  return new Response(null, {status: 302, headers: {
    Location: '/downloads/Linework-Programme-Template.xlsx', 'Cache-Control': 'no-store'
  }});
}
