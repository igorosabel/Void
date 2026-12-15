import { Component } from '@angular/core';
import { RouterLink, RouterLinkActive } from '@angular/router';
import { TranslatePipe } from '@ngx-translate/core';

@Component({
  selector: 'app-public-footer',
  imports: [RouterLink, RouterLinkActive, TranslatePipe],
  templateUrl: './public-footer.html',
  styleUrl: './public-footer.scss',
})
export default class PublicFooter {}
