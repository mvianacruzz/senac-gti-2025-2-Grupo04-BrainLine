const express = require('express');
const bodyParser = require('body-parser');
const app = express();
app.use(bodyParser.json());

const users = {
  'u1': { id: 'u1', name: 'Maiara', interests: ['tech','sustainability'] }
};

app.get('/profile/:id', (req,res)=>{
  const u = users[req.params.id];
  if(!u) return res.status(404).json({error:'not found'});
  res.json(u);
});

app.get('/health',(req,res)=>res.json({status:'ok'}));

const PORT = process.env.PORT || 3000;
app.listen(PORT, ()=>console.log("user-profile running"));
