import { defineConfig, devices } from '@playwright/test';

const useArtifact: boolean = process.env['VOID_E2E_ARTIFACT'] === '1';

const pythonCommand: string = process.platform === 'win32' ? 'python' : 'python3';

export default defineConfig({
  testDir: './e2e',
  fullyParallel: true,
  forbidOnly: true,
  retries: 0,
  workers: 1,

  reporter: [['list'], ['html', { open: 'never' }]],

  outputDir: 'test-results',

  use: {
    baseURL: 'http://127.0.0.1:4300',
    trace: 'retain-on-failure',
    screenshot: 'only-on-failure',
  },

  projects: [
    {
      name: 'chromium',
      use: {
        ...devices['Desktop Chrome'],
      },
    },
  ],

  webServer: {
    command: useArtifact
      ? `${pythonCommand} scripts/validate-preview-seo.py --serve`
      : 'npm run start:preview -- --host 127.0.0.1 --port 4300 --live-reload=false --hmr=false',
    url: 'http://127.0.0.1:4300',
    reuseExistingServer: false,
    timeout: 120000,
  },
});
