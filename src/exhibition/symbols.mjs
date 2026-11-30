// All symbol sizes stay fixed. Only count/fraction or the leaf tip position encodes value.
export const PAW_PATH='M-3.8,2.9C-4.7,1.2 -2.6,-1.1 0,-1.1C2.6,-1.1 4.7,1.2 3.8,2.9C2.8,4.5 1.1,3.4 0,3.4C-1.1,3.4 -2.8,4.5 -3.8,2.9ZM-4.9,-1.7a1.25,1.75 -25 1,0 2.5,0a1.25,1.75 -25 1,0 -2.5,0ZM-2.3,-3.8a1.3,1.8 -8 1,0 2.6,0a1.3,1.8 -8 1,0 -2.6,0ZM.8,-3.8a1.3,1.8 8 1,0 2.6,0a1.3,1.8 8 1,0 -2.6,0ZM3.1,-1.7a1.25,1.75 25 1,0 2.5,0a1.25,1.75 25 1,0 -2.5,0Z';
export const MED_PATH='M-1.05,-4.3H1.05V-1.05H4.3V1.05H1.05V4.3H-1.05V1.05H-4.3V-1.05H-1.05ZM-2,-2L-3,-3M2,-2L3,-3M2,2L3,3M-2,2L-3,3';
export const DOG_UNIT=1000;
export function symbolParts(value,unit=1){const n=value/unit,full=Math.floor(n),fraction=n-full;return Array.from({length:Math.ceil(n)},(_,i)=>i<full?1:fraction);}
export function leafPath(base,tip,width){const mid=(base+tip)/2;return `M0,${-base}C${width},${-mid} ${width},${-mid} 0,${-tip}C${-width},${-mid} ${-width},${-mid} 0,${-base}Z`;}
