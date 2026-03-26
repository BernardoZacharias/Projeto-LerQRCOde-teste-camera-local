const express = require("express");
const cors = require("cors");

const app = express();
const PORT = 3000;

app.use(cors());
app.use(express.json());

app.get("/", (req, res) => {
  res.send("API do drone funcionando");
});

app.post("/api/leituras", (req, res) => {
  console.log("Leitura recebida:", req.body);

  res.status(201).json({
    sucesso: true,
    mensagem: "Leitura recebida com sucesso"
  });
});

app.listen(PORT, () => {
  console.log(`Servidor rodando em http://localhost:${PORT}`);
});
