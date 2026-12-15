import { Component } from '@angular/core';
import HomeHero from '@app/features/public/home/sections/hero/home-hero';
import HomeHistory from '@app/features/public/home/sections/history/home-history';
import HomePillars from '@app/features/public/home/sections/pillars/home-pillars';

@Component({
  selector: 'app-home',
  imports: [HomeHero, HomeHistory, HomePillars],
  templateUrl: './home.html',
  styleUrl: './home.scss',
})
export default class Home {}
