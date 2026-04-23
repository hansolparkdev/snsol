import createClient from 'openapi-fetch';

const BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? 'http://localhost:8000';

type Paths = Record<string, unknown>;

export const apiClient = createClient<Paths>({
  baseUrl: BASE_URL,
  credentials: 'include',
});
