import os
import webbrowser

URL = "script aqui/here"

html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>CRM PRO</title>

<style>
body {{
    font-family: Arial;
    background:#f4f6fb;
    margin:0;
}}

.container {{
    display:flex;
}}

.form {{
    width:300px;
    background:white;
    padding:20px;
}}

.table {{
    flex:1;
    padding:20px;
}}

input, select, textarea {{
    width:100%;
    margin-bottom:8px;
    padding:8px;
}}

button {{
    padding:8px;
    margin:2px;
    cursor:pointer;
}}

table {{
    width:100%;
    background:white;
    border-collapse:collapse;
}}

td, th {{
    border:1px solid #ddd;
    padding:6px;
}}

.status-novo {{color:blue}}
.status-fechado {{color:green}}
</style>

</head>
<body>

<div class="container">

<div class="form">

<h3>Novo Lead</h3>

<input id="nome" placeholder="Nome">
<input id="instagram" placeholder="Instagram">
<input id="telefone" placeholder="Telefone">
<input id="site" placeholder="Site">

<select id="anuncio">
<option>Sim</option>
<option>Não</option>
</select>

<select id="qualidade">
<option>Alta</option>
<option>Média</option>
<option>Baixa</option>
</select>

<input id="endereco" placeholder="Endereço">

<textarea id="info" placeholder="Informação"></textarea>
<textarea id="comentario" placeholder="Comentário"></textarea>

<button onclick="salvar()">Salvar</button>

</div>

<div class="table">

<h3>Leads</h3>

<table id="tabela"></table>

</div>

</div>

<script>

let leads = []

function salvar() {{

const lead = {{
    id: Date.now(),
    nome: nome.value,
    instagram: instagram.value,
    telefone: telefone.value,
    site: site.value,
    anuncio: anuncio.value,
    qualidade: qualidade.value,
    endereco: endereco.value,
    info: info.value,
    comentario: comentario.value,
    status: "Novo"
}}

leads.push(lead)
render()

// envia pro google
const form = new FormData()
for (let k in lead) {{
    form.append(k, lead[k])
}}

fetch("{URL}", {{
    method:"POST",
    body:form
}})

}}

function deletar(id) {{

leads = leads.filter(l => l.id != id)
render()

fetch("{URL}?action=delete&id="+id)

}}

function render() {{

let html = "<tr><th>Nome</th><th>Status</th><th>Ações</th></tr>"

leads.forEach(l => {{

html += `
<tr>
<td>${{l.nome}}</td>
<td>${{l.status}}</td>
<td>
<button onclick="deletar(${{l.id}})">Excluir</button>
</td>
</tr>
`

}})

tabela.innerHTML = html

}}

</script>

</body>
</html>
"""

open("crm_pro.html","w",encoding="utf-8").write(html)
webbrowser.open("crm_pro.html")