import { Component, Input, OnChanges, ElementRef, SimpleChanges } from '@angular/core';
import { icons, createElement } from 'lucide';

@Component({
  selector: 'app-icon',
  standalone: true,
  template: ''
})
export class IconComponent implements OnChanges {
  @Input() name!: string;
  @Input() size: number | string = 24;
  @Input() color: string = 'currentColor';
  @Input() strokeWidth: number | string = 2;

  constructor(private el: ElementRef) {}

  ngOnChanges(changes: SimpleChanges) {
    if (this.name && icons[this.name as keyof typeof icons]) {
      const iconData = icons[this.name as keyof typeof icons];
      const svg = createElement(iconData);
      svg.setAttribute('width', this.size.toString());
      svg.setAttribute('height', this.size.toString());
      svg.setAttribute('stroke', this.color);
      svg.setAttribute('stroke-width', this.strokeWidth.toString());
      
      this.el.nativeElement.innerHTML = '';
      this.el.nativeElement.appendChild(svg);
    }
  }
}
