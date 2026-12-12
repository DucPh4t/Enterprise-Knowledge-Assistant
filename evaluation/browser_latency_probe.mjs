// Measurement-only Chromium harness; uses the product SSE parser, without product UI changes.
import { chromium } from '../frontend/node_modules/@playwright/test/index.mjs'
import { build } from '../frontend/node_modules/esbuild/lib/main.js'
import { createInterface } from 'node:readline'

if (process.argv[2] === '--bundle') {
  const out = await build({ entryPoints: ['frontend/src/lib/sse.ts'], bundle: true, write: false, format: 'esm' })
  process.stdout.write(out.outputFiles[0].text)
} else {
  const base = process.argv[2]
  const browser = await chromium.launch({ headless: true })
  try {
    const page = await browser.newPage()
    await page.goto(base)
    console.log(JSON.stringify({ ready: true, browser_version: browser.version() }))
    for await (const line of createInterface({ input: process.stdin })) {
      try {
        const result = await page.evaluate(async (payload) => {
          const { parseSSE } = await import('/parser.js')
          document.querySelector('#answer').textContent = ''
          const start = performance.now()
          const response = await fetch('/probe', {
            method: 'POST', headers: { 'content-type': 'application/json' },
            body: JSON.stringify(payload), signal: AbortSignal.timeout(240000),
          })
          if (!response.ok || !response.body) throw new Error(`HTTP ${response.status}`)
          let progress = null, visible = null, done = false, error = null
          for await (const frame of parseSSE(response.body)) {
            if (frame.event === 'progress' && progress === null) progress = performance.now() - start
            if (frame.event === 'delta' && frame.data.text) {
              document.querySelector('#answer').append(document.createTextNode(frame.data.text))
              if (visible === null) {
                // Give Chromium an opportunity to paint the first received answer batch.
                await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)))
                visible = performance.now() - start
              }
            }
            if (frame.event === 'error') error = frame.data.code
            if (frame.event === 'done') done = true
          }
          return { time_to_first_progress_ms: progress, time_to_first_visible_answer_ms: visible,
            browser_total_ms: performance.now() - start, done, error }
        }, JSON.parse(line))
        console.log(JSON.stringify(result))
      } catch (error) {
        console.log(JSON.stringify({ done: false, error: error.name }))
      }
    }
  } finally { await browser.close() }
}
