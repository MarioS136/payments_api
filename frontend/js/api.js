const API="http://127.0.0.1:8000";

async function apiListar(filtro){
    const res=await fetch(`${API}/payments`);
    return res.json();
}

async function apiCriar(amount, phone, reference){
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
    return {ok: res.ok, data: data};
}

async function apiMudarStatus(id, status){
    await fetch(`${API}/payments/webhook`, {
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({payment_id: id, status: status})
    });
}

async function apiReembolsar(id){
    await fetch(`${API}/payments/${id}/refund`, {method: "POST"});
}