import { Component } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import PublicFooter from '@app/features/public/layout/footer/public-footer';
import PublicHeader from '@app/features/public/layout/header/public-header';

@Component({
  selector: 'app-public-layout',
  imports: [RouterOutlet, PublicHeader, PublicFooter],
  templateUrl: './public-layout.html',
  styleUrl: './public-layout.scss',
})
export default class PublicLayout {}
