\# Armário Inteligente



Sistema simples em Flask para registrar retirada e devolução de ferramentas.



\## Rotas

\- `POST /retirada` → registra retirada (funcionario, ferramenta).

\- `POST /devolucao` → registra devolução.

\- `GET /historico` → lista todos os registros.



\## Exemplo de JSON para retirada

```json

{

&nbsp; "funcionario": "Júlia Curty Saito",

&nbsp; "ferramenta": "Paquímetro"

}



