document.addEventListener('DOMContentLoaded', function () {

    /* ---------- Completar tarea ---------- */
    const adviceModalEl = document.getElementById('adviceModal');
    const adviceModal = new bootstrap.Modal(adviceModalEl);
    const adviceTaskTitle = document.getElementById('adviceTaskTitle');
    const adviceQuoteText = document.getElementById('adviceQuoteText');

    document.querySelectorAll('.complete-form').forEach(function (form) {
        form.addEventListener('submit', function (event) {
            event.preventDefault();

            const tareaId = form.dataset.id;
            const titulo = form.dataset.titulo;
            const btn = form.querySelector('.check-btn');

            btn.disabled = true;
            btn.innerHTML = '<i class="bi bi-hourglass-split"></i>';

            fetch(`/completar/${tareaId}`, { method: 'POST' })
                .then(function (response) {
                    if (!response.ok) {
                        throw new Error('No se pudo completar la tarea');
                    }
                    return response.json();
                })
                .then(function (data) {
                    adviceTaskTitle.textContent = `Completaste: "${titulo}"`;
                    adviceQuoteText.textContent = data.consejo;
                    adviceModal.show();

                    // Al cerrar el modal, refrescamos para que la tarea
                    // pase a la sección de "Completadas"
                    adviceModalEl.addEventListener('hidden.bs.modal', function () {
                        window.location.reload();
                    }, { once: true });
                })
                .catch(function (error) {
                    console.error(error);
                    btn.disabled = false;
                    btn.innerHTML = '<i class="bi bi-circle"></i>';
                    alert('Ocurrió un error al completar la tarea. Intenta de nuevo.');
                });
        });
    });

    /* ---------- Eliminar tarea ---------- */
    const deleteModalEl = document.getElementById('deleteModal');
    const deleteModal = new bootstrap.Modal(deleteModalEl);
    const deleteTaskTitle = document.getElementById('deleteTaskTitle');
    const deleteForm = document.getElementById('deleteForm');

    document.querySelectorAll('.delete-trigger').forEach(function (btn) {
        btn.addEventListener('click', function () {
            const tareaId = btn.dataset.id;
            const titulo = btn.dataset.titulo;

            deleteTaskTitle.textContent = titulo;
            deleteForm.action = `/eliminar/${tareaId}`;
            deleteModal.show();
        });
    });

});
