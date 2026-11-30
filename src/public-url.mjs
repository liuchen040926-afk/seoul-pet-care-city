// Static paths on the hosted preview; local Blob URLs in the offline edition.
export function publicUrl(path){
 const key=path.replace(/^\/+/,''),embedded=globalThis.__SEOUL_EMBEDDED_ASSETS__?.[key];
 if(embedded){if(!embedded.url){const bytes=Uint8Array.from(atob(embedded.content),c=>c.charCodeAt(0));embedded.url=URL.createObjectURL(new Blob([bytes],{type:embedded.type}));}return embedded.url;}
 return import.meta.env.BASE_URL+key;
}
