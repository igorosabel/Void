import { Component } from '@angular/core';
import { TranslatePipe } from '@ngx-translate/core';

@Component({
  selector: 'app-home-pillars',
  imports: [TranslatePipe],
  templateUrl: './home-pillars.html',
  styleUrl: './home-pillars.scss',
})
export default class HomePillars {}
