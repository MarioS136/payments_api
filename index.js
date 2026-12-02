const API="http://127.0.0.1:8000";

async function criar(){
    const res = await fetch(`${API}/payments/initiate`, {
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({
            amount: parseInt(document.getElementById("amount").value),
            currency: "AOA",
            phone: document.getElementById("phone").value,
            reference: document.getElementById("reference").value
        })
    });
    const data=await res.json();
    if(!res.ok){
        document.getElementById("msg").innerText="Erro: " + (data.detail?.[0]?.msg || JSON.stringify(data.detail));
        document.getElementById("msg").style.color="red";
        return;
    }
    document.getElementById("msg").style.color="green"; //.innerText="Criado! ID: " + (data.payment_id || data.id) + " - Status: " + data.status;
    listar();
}

async function mudarStatus(id, status){
    await fetch(`${API}/payments/webhook`, {
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({payment_id: id, status: status})
    });
    listar();
}

async function reembolsar(id){
    await fetch(`${API}/payments/${id}/refund`, {method: "POST"});
    listar();
}

let filtroAtual=null;

async function listar(filtro){
    if(filtro !== undefined){
        filtroAtual=filtro;
    }

    const res=await fetch(`${API}/payments`);
    let dados=await res.json();
    if(filtro){
        dados=dados.filter(p=>p.status===filtro);
    }
    if(dados.length===0){
        document.getElementById("lista").innerHTML="<p>Nenhum pagamento com esse status.</p>";
        return;
    }

    const pago=dados.filter(p=>p.status=='paid').reduce((s, p)=> s+p.amount, 0);
    const pend=dados.filter(p=>p.status=='pending'). length;
    const reemb=dados.filter(p=>p.status=='refunded').length;

    const termo=document.getElementById("pesquisa").value.toLowerCase().trim();
    if(termo){
        dados=dados.filter(p=>
            p.reference.toLowerCase().includes(termo) ||
            p.phone.includes(termo)
        );
    }

    document.getElementById("totalPago").innerText=pago + "Kz";
    document.getElementById("totalPendente").innerText=pend;
    document.getElementById("totalRefund").innerText=reemb;

    document.getElementById("lista").innerHTML=dados.map(p => `
        <div class="item">
            <div><b>${p.amount} Kz</b><br><small>${p.reference} - ${p.phone}</small><br><small>ID: ${p.id}</small></div>
            <div style="text-align:right">
                <span class="badge ${p.status}">${p.status}</span><br><br>
                <button onclick="mudarStatus('${p.id}', 'paid')" style="width:auto; padding:6px;">Marcar Pago</button>
                <button onclick="reembolsar('${p.id}')" class="refund" style="width:auto; padding:6px;">Reemnolsar</button>        
            </div>
        </div>
        `).join("");
}
listar();
