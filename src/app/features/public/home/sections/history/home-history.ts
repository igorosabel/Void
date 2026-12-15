import { Component } from '@angular/core';
import { TranslatePipe } from '@ngx-translate/core';

@Component({
  selector: 'app-home-history',
  imports: [TranslatePipe],
  templateUrl: './home-history.html',
  styleUrl: './home-history.scss',
})
export default class HomeHistory {}
