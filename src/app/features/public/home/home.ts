import { Component } from '@angular/core';
import HomeCivilizations from '@app/features/public/home/sections/civilizations/home-civilizations';
import HomeEcosystem from '@app/features/public/home/sections/ecosystem/home-ecosystem';
import HomeHero from '@app/features/public/home/sections/hero/home-hero';
import HomeHistory from '@app/features/public/home/sections/history/home-history';
import HomeNulThreat from '@app/features/public/home/sections/nul-threat/home-nul-threat';
import HomePillars from '@app/features/public/home/sections/pillars/home-pillars';
import HomeStatus from '@app/features/public/home/sections/status/home-status';

@Component({
  selector: 'app-home',
  imports: [
    HomeHero,
    HomeHistory,
    HomePillars,
    HomeCivilizations,
    HomeNulThreat,
    HomeEcosystem,
    HomeStatus,
  ],
  templateUrl: './home.html',
  styleUrl: './home.scss',
})
export default class Home {}
