import { Component } from '@angular/core';
import HomeCivilizations from '@app/features/public/home/sections/civilizations/home-civilizations';
import HomeHero from '@app/features/public/home/sections/hero/home-hero';
import HomeHistory from '@app/features/public/home/sections/history/home-history';
import HomeNulThreat from '@app/features/public/home/sections/nul-threat/home-nul-threat';
import HomePillars from '@app/features/public/home/sections/pillars/home-pillars';

@Component({
  selector: 'app-home',
  imports: [HomeHero, HomeHistory, HomePillars, HomeCivilizations, HomeNulThreat],
  templateUrl: './home.html',
  styleUrl: './home.scss',
})
export default class Home {}
