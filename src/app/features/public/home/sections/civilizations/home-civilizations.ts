import { Component } from '@angular/core';
import { TranslatePipe } from '@ngx-translate/core';

type CivilizationId = 'humans' | 'nexari' | 'varkhan' | 'aqualis' | 'elyth' | 'kryon';

@Component({
  selector: 'app-home-civilizations',
  imports: [TranslatePipe],
  templateUrl: './home-civilizations.html',
  styleUrl: './home-civilizations.scss',
})
export default class HomeCivilizations {
  protected readonly civilizations: readonly CivilizationId[] = [
    'humans',
    'nexari',
    'varkhan',
    'aqualis',
    'elyth',
    'kryon',
  ];
}
