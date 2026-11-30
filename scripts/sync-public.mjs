import fs from 'node:fs';fs.rmSync('public/data',{recursive:true,force:true});fs.cpSync('data','public/data',{recursive:true});
