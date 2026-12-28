const node=tag=>document.createElement(tag);
function surface(w,h) {
    const canvas=node("canvas"); canvas.width=w; canvas.height=h;
    return canvas;
}
const gray = n => Array.from({length:1<<n},(_,i) => {
    const x=Math.round(255*i/((1<<n)-1)).toString(16).padStart(2,"0");
    return "#"+x+x+x;
});
function planar(data, g, frame, palette, transparent=false) {
    const {width:w,height:h}=g, planes=g.planes ?? 4;
    const stride=g.rowBytes ?? (Math.ceil(w/16)*2*planes);
    const start=g.offset+frame*(g.frameBytes ?? h*stride);
    if(!g.strips && (start<0 || start+(h-1)*stride+Math.ceil(w/16)*2*planes>data.length))
        throw Error("Frame extends beyond its source file");
    const canvas=surface(w,h), ctx=canvas.getContext("2d");
    const img=ctx.createImageData(w,h), rgb = str => parseInt(str.slice(1),16);
    const colors=(palette ?? gray(g.strips ? 3 : planes)).map(rgb);
    const rows=g.rowPalettes?.map(row=>row.map(rgb));
    function paint(x,y,index) {
        const c=rows?.[y]?.[index] ?? colors[index];
        const p=4*(y*w+x); img.data[p]=c>>16; img.data[p+1]=(c>>8)&255;
        img.data[p+2]=c&255; img.data[p+3]=transparent && !index ? 0 : 255;
    }
    function strip(x0,y0,height,offset,lineBytes,nbits,width) {
        for(let y=0;y<height;y++) for(let x=0;x<width;x++) {
            const planarMajor=g.layout==="plane-major";
            const rowWidth=Math.ceil(width/16)*2;
            const at=planarMajor ? offset+y*rowWidth+(x>>3) : offset+y*lineBytes+(x>>4)*2*nbits+((x>>3)&1);
            let v=0;
            for(let p=0;p<nbits;p++) v|=((data[at+(planarMajor ? h*rowWidth : 2)*p]>>(7-(x&7)))&1)<<p;
            if(!g.strips || v) paint(x0+x,y0+y,v);
        }
    }
    if(g.strips) for(const s of g.strips) strip(s.x,s.y,s.rows,s.offset,6,3,16);
    else strip(0,0,h,start,stride,planes,w);
    ctx.putImageData(img,0,0); return canvas;
}
export {surface,planar,gray};
