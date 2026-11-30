from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.db.models import Q
from .models import Producto, Cliente


class ProductoListView(ListView):
    model = Producto
    template_name = 'inventario/producto_list.html'
    context_object_name = 'productos'
    paginate_by = 6

    def get_queryset(self):
        queryset = super().get_queryset()
        q = self.request.GET.get('q')
        if q:
            queryset = queryset.filter(
                Q(nombre__icontains=q) |
                Q(codigo_barras__icontains=q) |
                Q(categoria__nombre__icontains=q)
            )
        return queryset


class ProductoCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Producto
    fields = ['nombre', 'categoria', 'precio', 'stock', 'codigo_barras', 'imagen']
    template_name = 'inventario/producto_form.html'
    success_url = reverse_lazy('producto_list')
    success_message = "¡Producto %(nombre)s registrado correctamente!"


class ProductoUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Producto
    fields = ['nombre', 'categoria', 'precio', 'stock', 'codigo_barras', 'imagen']
    template_name = 'inventario/producto_form.html'
    success_url = reverse_lazy('producto_list')
    success_message = "¡Precios/Stock de %(nombre)s actualizados!"


class ProductoDeleteView(LoginRequiredMixin, DeleteView):
    model = Producto
    template_name = 'inventario/producto_confirm_delete.html'
    success_url = reverse_lazy('producto_list')

    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)