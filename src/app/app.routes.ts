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
          headingKey: 'public.legal.terms.title',
        },
        loadComponent: (): Promise<typeof import('@app/features/public/legal/legal-placeholder')> =>
          import('@app/features/public/legal/legal-placeholder'),
      },
      {
        path: 'privacy',
        data: {
          headingKey: 'public.legal.privacy.title',
        },
        loadComponent: (): Promise<typeof import('@app/features/public/legal/legal-placeholder')> =>
          import('@app/features/public/legal/legal-placeholder'),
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
