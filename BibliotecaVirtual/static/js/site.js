$(function () {
    $("[data-confirmar]").on("click", function (event) {
        if (!window.confirm($(this).data("confirmar"))) event.preventDefault();
    });
});
