import { Component } from '@angular/core';
import HomeHero from '@app/features/public/home/sections/hero/home-hero';
import HomeHistory from '@app/features/public/home/sections/history/home-history';

@Component({
  selector: 'app-home',
  imports: [HomeHero, HomeHistory],
  templateUrl: './home.html',
  styleUrl: './home.scss',
})
export default class Home {}
