import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'
import { reconcileWorkspace } from './components/workspace'
import { App } from './App'
import { auth } from './lib/auth'
import './styles.css'

const queryClient = new QueryClient({
  defaultOptions: { queries: { retry: false } },
})

const unsubscribe = auth.onClear(() => {
  const { user, notice } = auth.getSnapshot()
  reconcileWorkspace(user?.id ?? null, notice)
  void queryClient.cancelQueries()
  queryClient.clear()
})

if (import.meta.hot) import.meta.hot.dispose(unsubscribe)

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <QueryClientProvider client={queryClient}>
      <BrowserRouter>
        <App />
      </BrowserRouter>
    </QueryClientProvider>
  </StrictMode>,
)

void auth.start()
