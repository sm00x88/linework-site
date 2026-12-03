import { createHash } from 'node:crypto';
import { getStore } from '@netlify/blobs';

export const config = { path: '/launch-signup' };

export default async function signup(request) {
  const url = new URL(request.url);
  if (request.method !== 'POST') return new Response('Use the launch form.', {status: 405, headers: {Allow: 'POST'}});
  const origin = request.headers.get('origin');
  if (origin && origin !== url.origin) return new Response('Invalid origin.', {status: 403});
  if (!request.headers.get('content-type')?.startsWith('application/x-www-form-urlencoded')) {
    return new Response('Use the launch form.', {status: 415});
  }
  const raw = await request.text();
  if (raw.length > 2048) return new Response('Form too large.', {status: 413});
  const fields = new URLSearchParams(raw);
  const email = (fields.get('email') || '').trim().toLowerCase();
  if (email.length > 254 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    return new Response('Please enter a valid email address.', {status: 400});
  }
  const source = fields.get('page') || '/';
  const page = /^\/(?:[a-z0-9-]+\/){0,3}$/.test(source) ? source : '/';
  if (!fields.get('website')) {
    try {
      const key = createHash('sha256').update(email).digest('hex');
      await getStore('launch-list').setJSON(key, {email, page, joined: new Date().toISOString()}, {onlyIfNew: true});
    } catch {
      return new Response('Your email could not be saved. Please try again or email hello@lineworkstudio.co.uk.', {status: 503});
    }
  }
  if (request.headers.get('accept')?.includes('application/json')) {
    return Response.json({saved: true}, {headers: {'Cache-Control': 'no-store'}});
  }
  return Response.redirect(new URL('/launch-thanks/', url), 303);
}
