const express = require('express');
const bodyParser = require('body-parser');
const fetch = require('node-fetch');

const app = express();
app.use(bodyParser.json());

app.get('/feed/:userId', async (req,res)=>{
  const userId = req.params.userId;
  const rec = await fetch('http://recommender:8000/recommend',{
    method:'POST',
    body: JSON.stringify({user_id:userId}),
    headers:{'Content-Type':'application/json'}
  });
  const recJson = await rec.json();
  res.json({userId, feed: recJson.recommendations});
});

app.get('/health',(req,res)=>res.json({status:'ok'}));

app.listen(3000, ()=>console.log('feed running'));
