async function cargarProductos() {
    const response = await fetch("http://localhost:8000/products/");
    const data = await response.json();

    const tabla = document.getElementById("tabla-usuarios");

    if (!Array.isArray(data) || data.length === 0) return;

    // Crear encabezados automaticamente
    const thead = document.getElementById("encabezado");
    thead.innerHTML = `
        <tr>
            ${Object.keys(data[0])
                .map(key => `<th>${key}</th>`)
                .join("")}
        </tr>
    `;

    // Crear filas automaticamente
    tabla.innerHTML = data.map(row => `
        <tr>
            ${Object.values(row)
                .map(value => `<td>${value}</td>`)
                .join("")}
        </tr>
    `).join("");
}

cargarProductos();
