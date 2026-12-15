import { Component } from '@angular/core';
import { TranslatePipe } from '@ngx-translate/core';

@Component({
  selector: 'app-home-status',
  imports: [TranslatePipe],
  templateUrl: './home-status.html',
  styleUrl: './home-status.scss',
})
export default class HomeStatus {}
