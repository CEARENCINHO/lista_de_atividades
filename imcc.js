function text_predefinido(){
    document.getElementById("saida").innerHTML = "Seu IMC irá aparecer aqui";
}

function exibir_saida(result){

    result = parseFloat(result);
    
    if (result > 40.0){
        document.getElementById("saida").innerHTML = "Seu IMC " + result + " Obesidade Mórbida (GRAU III)";
        
    } else if (result >= 35){
        document.getElementById("saida").innerHTML = "Seu IMC " + result + " Obesidade Severa (GRAU II)";
        
    } else if (result >= 30){
        document.getElementById("saida").innerHTML = "Seu IMC " + result + " Obesidade (GRAU I)";
        
    } else if (result >= 25){
        document.getElementById("saida").innerHTML = "Seu IMC " + result + " Sobrepeso";
        
    } else if (result >= 18.5){
        document.getElementById("saida").innerHTML = "Seu IMC " + result + " Normal";
        
    } else {
        document.getElementById("saida").innerHTML = "Seu IMC " + result + " Baixo peso";
        
    };
    
}

function calcular(){
    console.log('calculando');
    //verificar se o usuario preencheu corretamente 
    if (document.getElementById("altura").value == ""){
        alert('Preencha o campo');
        document.getElementById('altura').style.borderColor = "red";
        document.getElementById('altura').style.backgroundColor = "#ffe5e5";
        document.getElementById('altura').focus();
        return false;
    }

    if (document.getElementById("peso").value == ""){
        alert('Preencha o campo');
        document.getElementById('peso').style.borderColor = "red";
        document.getElementById('peso').style.backgroundColor = "#ffe5e5";
        document.getElementById('peso').focus();
        return false;
    }

    var peso = parseFloat(document.getElementById("peso").value);
    var altura = parseFloat(document.getElementById("altura").value);
    var resultado = peso / (altura * altura);
    var resultado = resultado.toFixed(1);
    exibir_saida(resultado)
    
    return true;

}

