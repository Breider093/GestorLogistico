from django.shortcuts import render, get_object_or_404, redirect
from .models import Producto
from django.utils import timezone
from core.models import Empresa
from django.db.models import Q

def listar_productos(request):
    productos = Producto.objects.all()
    return render(request, 'producto-lista.html', {'productos': productos})

def crear_producto(request):
    if request.method == 'POST':
        descripcion = request.POST.get('descripcion')
        tipo_producto = request.POST.get('tipo_producto')
        peso = request.POST.get('peso')
        precio_alquiler = request.POST.get('precio_alquiler')
        precio_reposicion = request.POST.get('precio_reposicion')
        manual = request.FILES.get('manual')
        ficha_tecnica = request.FILES.get('ficha_tecnica')

        # Requiere lógica para determinar empresa, código, etc.
        empresa = Empresa.objects.first()  # ⚠️ Temporal: usa la empresa del usuario logueado
        codigo = f"PRD-{timezone.now().strftime('%Y%m%d%H%M%S')}"  # Código autogenerado único

        producto = Producto.objects.create(
            id_empresa=empresa,
            codigo=codigo,
            nombre=descripcion,
            descripcion=descripcion,
            tipo_producto=tipo_producto.lower(),
            peso_kg=peso,
            precio_alquiler=precio_alquiler,
            precio_reposicion=precio_reposicion,
            precio_venta=0,  # Puedes ajustarlo si lo usarás
            stock_disponible=0,
            manual=manual,
            ficha_tecnica=ficha_tecnica,
            categoria="Sin categoría",  # Puedes reemplazarlo o incluirlo en el formulario
            estado="activo",
            created_at=timezone.now(),
            created_by=request.user.username if request.user.is_authenticated else "sistema"
        )
        # Aquí podrías redirigir a una página de éxito o mostrar un mensaje
    return render(request, 'producto-nuevo.html')

def productos_vinculados(request):
    # Aquí iría la lógica para mostrar productos vinculados
    return render(request, 'productos-vinculados-lista.html')

def vincular_producto(request):
    from proveedores.models import Proveedor
    from .models import ProductoProveedor
    
    productos = Producto.objects.all()
    proveedores = Proveedor.objects.all()
    
    if request.method == 'POST':
        producto_id = request.POST.get('producto')
        proveedor_id = request.POST.get('proveedor')
        subarriendo = request.POST.get('subarriendo', 0)
        habilitado = request.POST.get('habilitado', False) == 'on'
        
        # Validar que el producto y proveedor existan
        try:
            producto = Producto.objects.get(id_producto=producto_id)
            proveedor = Proveedor.objects.get(id=proveedor_id)
            
            # Verificar si ya existe la vinculación
            vinculo, created = ProductoProveedor.objects.get_or_create(
                producto=producto,
                proveedor=proveedor,
                defaults={
                    'subarriendo': subarriendo,
                    'habilitado': habilitado
                }
            )
            
            # Si ya existía, actualizar los valores
            if not created:
                vinculo.subarriendo = subarriendo
                vinculo.habilitado = habilitado
                vinculo.save()
                
            # Aquí podrías añadir un mensaje de éxito
            return redirect('productos_vinculados')
            
        except (Producto.DoesNotExist, Proveedor.DoesNotExist):
            # Manejar el error si el producto o proveedor no existe
            pass
    
    context = {
        'productos': productos,
        'proveedores': proveedores
    }
    return render(request, 'producto-vincular.html', context)

def buscar_producto(request):
    productos = Producto.objects.all()
    if request.method == 'POST':
        filtro = request.POST.get('filtro', '').strip()
        if filtro:
            productos = productos.filter(
                Q(nombre__icontains=filtro) |
                Q(descripcion__icontains=filtro) |
                Q(codigo__icontains=filtro) |
                Q(tipo_producto__icontains=filtro)
            )
    return render(request, 'producto-lista.html', {'productos': productos})

def editar_producto(request, codigo):
    # Get product or return 404
    producto = get_object_or_404(Producto, codigo=codigo)
    
    if request.method == 'POST':
        # Update product data
        producto.descripcion = request.POST.get('descripcion')
        producto.nombre = request.POST.get('descripcion')
        producto.tipo_producto = request.POST.get('tipo_producto')
        producto.peso_kg = request.POST.get('peso')
        producto.precio_alquiler = request.POST.get('precio_alquiler')
        producto.precio_reposicion = request.POST.get('precio_reposicion')
        
        # Handle file uploads if new files were provided
        if 'manual' in request.FILES:
            # Si había un manual anterior, lo eliminamos
            if producto.manual:
                producto.manual.delete()
            producto.manual = request.FILES['manual']
            
        if 'ficha_tecnica' in request.FILES:
            # Si había una ficha técnica anterior, la eliminamos
            if producto.ficha_tecnica:
                producto.ficha_tecnica.delete()
            producto.ficha_tecnica = request.FILES['ficha_tecnica']
            
        producto.updated_at = timezone.now()
        producto.updated_by = request.user.username if request.user.is_authenticated else "sistema"
        producto.save()
        
        return redirect('listar_productos')
        
    context = {
        'producto': producto,
        'tipo_producto_choices': Producto.TIPO_PRODUCTO_CHOICES,
        'archivos_actuales': {
            'manual': producto.manual.name if producto.manual else None,
            'ficha_tecnica': producto.ficha_tecnica.name if producto.ficha_tecnica else None
        }
    }
    return render(request, 'producto-editar.html', context)