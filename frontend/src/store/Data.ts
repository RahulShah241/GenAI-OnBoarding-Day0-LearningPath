/**
 * Backwards compatibility proxy for auth store.
 * Prefer importing `useAuthStore` from `@/store/authStore`.
 */
import { useAuthStore } from "./authStore";

export type { AuthUser, AuthStore as DataStore } from "./authStore";

export const Data = useAuthStore;
