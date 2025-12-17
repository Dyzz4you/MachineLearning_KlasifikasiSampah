let fileInput = document.getElementById("fileInput");
let preview = document.getElementById("preview");
let result = document.getElementById("result");
let loading = document.getElementById("loading");
let predictBtn = document.getElementById("predictBtn");
let clearBtn = document.getElementById("clearBtn");
let selectedFile = null;

fileInput.addEventListener("change", () => {
    selectedFile = fileInput.files[0];
    preview.innerHTML = "";
    result.innerText = "";
    if(!selectedFile) return;

    const reader = new FileReader();
    reader.onload = e => {
        preview.innerHTML = `<img src="${e.target.result}"/>`;
    };
    reader.readAsDataURL(selectedFile);
});

clearBtn.addEventListener("click", () => {
    fileInput.value = "";
    preview.innerHTML = "";
    result.innerText = "";
    selectedFile = null;
});

predictBtn.addEventListener("click", async () => {
    if(!selectedFile){
        alert("Silakan unggah gambar terlebih dahulu");
        return;
    }

    loading.classList.remove("hidden");
    result.innerText = "";

    let formData = new FormData();
    formData.append("file", selectedFile);

    try{
        const res = await fetch("http://localhost:8000/predict",{
            method:"POST",
            body:formData
        });
        const data = await res.json();
        result.innerText = `Jenis Sampah: ${data.label} (${data.confidence}%)`;
    }catch{
        result.innerText = "Gagal melakukan prediksi";
    }finally{
        loading.classList.add("hidden");
    }
});
