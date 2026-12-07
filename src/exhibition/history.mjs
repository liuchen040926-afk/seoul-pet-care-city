export const RESET_VIEW={mode:'combined',selected:null,order:'default',sortKey:'registered_dogs',modal:null,query:'',pair:['11680','11140'],zoom:1,posterSize:'square',mapMode:'3d',mapStyle:'art',mapExpanded:false,chartExpanded:false,mapView:null,sphereView:'sculpture',sphereAuto:false,sphereQuality:'normal',fingerprintTransform:{angle:0,zoom:1,x:0,y:0}};
export const createHistory=present=>({present:{...present},past:[],group:null});
export function historyReducer(state,action){
 if(action.type==='undo'){if(!state.past.length)return state;return{present:state.past.at(-1),past:state.past.slice(0,-1),group:null};}
 if(action.type!=='change')return state;
 const patch=Object.fromEntries(Object.entries(action.patch).map(([key,value])=>[key,typeof value==='function'?value(state.present[key]):value]));
 const next={...state.present,...patch};
 if(JSON.stringify(next)===JSON.stringify(state.present))return state;
 const grouped=action.group&&action.group===state.group;
 return{present:next,past:grouped?state.past:[...state.past.slice(-79),state.present],group:action.group||null};
}
