const button = document.querySelector("#confirm_login");
const username = document.querySelector("#username");
const password = document.querySelector("#password");

function check(){
    if (username.value == "John" && password.value == "hotdog321"){
        return true;
    } else {
        return false;
    }
}

button.addEventListener("click", () => {
    if (check()){
        window.location.replace("/admin.html")
    } else {
        alert("Incorrect username or password");
    }
})
