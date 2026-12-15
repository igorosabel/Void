import { Routes } from '@angular/router';
import PublicLayout from '@app/features/public/layout/public-layout';

const routes: Routes = [
  {
    path: '',
    component: PublicLayout,
    children: [
      {
        path: '',
        pathMatch: 'full',
        loadComponent: (): Promise<typeof import('@app/features/public/home/home')> =>
          import('@app/features/public/home/home'),
      },
      {
        path: 'terms',
        data: {
          documentKind: 'terms',
          headingKey: 'public.legal.terms.title',
        },
        loadComponent: (): Promise<typeof import('@app/features/public/legal/legal-page')> =>
          import('@app/features/public/legal/legal-page'),
      },
      {
        path: 'privacy',
        data: {
          documentKind: 'privacy',
          headingKey: 'public.legal.privacy.title',
        },
        loadComponent: (): Promise<typeof import('@app/features/public/legal/legal-page')> =>
          import('@app/features/public/legal/legal-page'),
      },
      {
        path: '**',
        loadComponent: (): Promise<typeof import('@app/features/public/not-found/not-found')> =>
          import('@app/features/public/not-found/not-found'),
      },
    ],
  },
];

export default routes;
