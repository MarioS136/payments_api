const API="http://127.0.0.1:8000";

async function criar(){
    const msg=document.getElementById("msg");
    const amount=parseInt(document.getElementById("amount").value);
    const phone=document.getElementById("phone").value.trim();
    const reference=document.getElementById("reference").value.trim();

    //validação antes de enviar pro backend
    if(!amount || isNaN(amount) || amount <=0){
        msg.innerText="Preenche o valor, tem que ser maior que 0";
        msg.style.color="red";
        return;
    }
    if(!phone){
        msg.innerText="Preenche o telefone";
        msg.style.color="red"
        return;
    }
    if(!reference){
        msg.innerText="Preenche a referência";
        msg.style.color="red"
        return;
    }

    //envia pro backend
    const res=await fetch(`${API}/payments/initiate`, {
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({
            amount:amount, 
            currency: "AOA", 
            phone:phone, 
            reference:reference})
    });
    const data=await res.json();

    //se o back rejeitar
    if(!res.ok){
        msg.innerText="Erro: " + (data.detail?.[0]?.msg || "Erro ao criar");
        msg.style.color="red"
        return;
    }

    //se deu certo
    msg.innerText="Criado! ID: " + (data.payment_id || data.id) + " - Status: " + data.status;
    msg.style.color="green"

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
