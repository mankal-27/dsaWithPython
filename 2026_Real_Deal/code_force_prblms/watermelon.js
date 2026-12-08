const fs = require('fs')

const input = fs.readFileSync(0, 'utf-8')
const w = Number(input)

if (Number.isInteger(w) && w > 2 && w-2 === 0){
    console.log("YES")
}else{
    console.log("NO")
}