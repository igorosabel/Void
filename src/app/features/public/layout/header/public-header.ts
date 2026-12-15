import { Component } from '@angular/core';
import { RouterLink, RouterLinkActive } from '@angular/router';
import { TranslatePipe } from '@ngx-translate/core';

@Component({
  selector: 'app-public-header',
  imports: [RouterLink, RouterLinkActive, TranslatePipe],
  templateUrl: './public-header.html',
  styleUrl: './public-header.scss',
})
export default class PublicHeader {}
