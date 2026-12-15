import { Component } from '@angular/core';
import { TranslatePipe } from '@ngx-translate/core';

interface EcosystemProject {
  readonly id: string;
  readonly url: string;
}

@Component({
  selector: 'app-home-ecosystem',
  imports: [TranslatePipe],
  templateUrl: './home-ecosystem.html',
  styleUrl: './home-ecosystem.scss',
})
export default class HomeEcosystem {
  protected readonly projects: readonly EcosystemProject[] = [
    {
      id: 'void',
      url: 'https://github.com/igorosabel/Void',
    },
    {
      id: 'apiVoid',
      url: 'https://github.com/igorosabel/ApiVoid',
    },
    {
      id: 'voidAdmin',
      url: 'https://github.com/igorosabel/VoidAdmin',
    },
    {
      id: 'voidUi',
      url: 'https://github.com/osumionline/void-ui',
    },
  ];

  protected readonly tools: readonly EcosystemProject[] = [
    {
      id: 'framework',
      url: 'https://github.com/osumionline/framework',
    },
    {
      id: 'websocket',
      url: 'https://github.com/osumionline/plugin-websocket',
    },
    {
      id: 'swagger',
      url: 'https://github.com/osumionline/swagger-to-angular',
    },
  ];
}
