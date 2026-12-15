import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';
import { TranslatePipe } from '@ngx-translate/core';

@Component({
  selector: 'app-home-hero',
  imports: [RouterLink, TranslatePipe],
  templateUrl: './home-hero.html',
  styleUrl: './home-hero.scss',
})
export default class HomeHero {}
