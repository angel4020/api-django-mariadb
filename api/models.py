# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class TieCategoria(models.Model):
    cat_id = models.AutoField(primary_key=True, db_comment='Id')
    cat_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'tie_categoria'


class TieCategoriaGasto(models.Model):
    catgas_id = models.AutoField(primary_key=True, db_comment='Id')
    catgas_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'tie_categoria_gasto'


class TieCliente(models.Model):
    cli_id = models.AutoField(primary_key=True, db_comment='Id')
    cli_nombre = models.CharField(max_length=255, db_comment='Nombre')
    cli_fechanacimiento = models.DateField(db_column='cli_fechaNacimiento', db_comment='FechaNacimiento')  # Field name made lowercase.
    cli_telefono = models.CharField(max_length=255, db_comment='Tel�fono')
    cli_fkdirrecion = models.ForeignKey('TieDireccion', models.DO_NOTHING, db_column='cli_fkdirrecion', db_comment='Dirrecion')
    cli_apellidopaterno = models.CharField(db_column='cli_apellidoPaterno', max_length=255, db_comment='ApellidoPaterno')  # Field name made lowercase.
    cli_apellidomaterno = models.CharField(db_column='cli_apellidoMaterno', max_length=255, db_comment='ApellidoMaterno')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'tie_cliente'


class TieColor(models.Model):
    col_id = models.AutoField(primary_key=True, db_comment='Id')
    col_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'tie_color'


class TieDetalleVenta(models.Model):
    detven_id = models.AutoField(primary_key=True, db_comment='Id')
    detven_cantidad = models.IntegerField(db_comment='Cantidad')
    detven_importetotal = models.DecimalField(db_column='detven_importeTotal', max_digits=12, decimal_places=2, db_comment='ImporteTotal')  # Field name made lowercase.
    detven_iva = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Iva')
    detven_fkventa = models.ForeignKey('TieVenta', models.DO_NOTHING, db_column='detven_fkventa', db_comment='Venta')
    detven_fkproducto = models.ForeignKey('TieProducto', models.DO_NOTHING, db_column='detven_fkproducto', db_comment='Producto')
    detven_preciounitario = models.DecimalField(db_column='detven_precioUnitario', max_digits=12, decimal_places=2, db_comment='PrecioUnitario')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'tie_detalle_venta'


class TieDireccion(models.Model):
    dir_id = models.AutoField(primary_key=True, db_comment='Id')
    dir_nombre = models.CharField(max_length=255, db_comment='Nombre')
    dir_calle = models.CharField(max_length=255, db_comment='Calle')
    dir_colonia = models.CharField(max_length=255, db_comment='Colonia')
    dir_numeroexterior = models.CharField(db_column='dir_numeroExterior', max_length=255, db_comment='NumeroExterior')  # Field name made lowercase.
    dir_codigopostal = models.CharField(db_column='dir_codigoPostal', max_length=255, db_comment='CodigoPostal')  # Field name made lowercase.
    dir_municipio = models.CharField(max_length=255, db_comment='Municipio')
    dir_estado = models.CharField(max_length=255, db_comment='Estado')

    class Meta:
        managed = False
        db_table = 'tie_direccion'


class TieDivisa(models.Model):
    div_id = models.AutoField(primary_key=True, db_comment='Id')
    div_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'tie_divisa'


class TieEmpleado(models.Model):
    emp_id = models.AutoField(primary_key=True, db_comment='Id')
    emp_nombre = models.CharField(max_length=255, db_comment='Nombre')
    emp_fkpuesto = models.ForeignKey('TiePuesto', models.DO_NOTHING, db_column='emp_fkpuesto', db_comment='Puesto')
    emp_telefono = models.CharField(max_length=255, db_comment='Tel�fono')
    emp_correo = models.CharField(max_length=255, db_comment='Correo')
    emp_dirrecion = models.CharField(max_length=255, db_comment='Dirrecion')
    emp_apellidopaterno = models.CharField(db_column='emp_apellidoPaterno', max_length=255, db_comment='ApellidoPaterno')  # Field name made lowercase.
    emp_apellidomaterno = models.CharField(db_column='emp_apellidoMaterno', max_length=255, db_comment='ApellidoMaterno')  # Field name made lowercase.
    emp_numeroempleado = models.IntegerField(db_column='emp_numeroEmpleado', db_comment='NumeroEmpleado')  # Field name made lowercase.
    emp_fechanacimiento = models.DateField(db_column='emp_fechaNacimiento', db_comment='FechaNacimiento')  # Field name made lowercase.
    emp_fktienda = models.ForeignKey('TieTienda', models.DO_NOTHING, db_column='emp_fktienda', db_comment='Tienda')

    class Meta:
        managed = False
        db_table = 'tie_empleado'


class TieGasto(models.Model):
    gas_id = models.AutoField(primary_key=True, db_comment='Id')
    gas_concepto = models.CharField(max_length=255, db_comment='Concepto')
    gas_costo = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Costo')
    gas_fkcategoriagasto = models.ForeignKey(TieCategoriaGasto, models.DO_NOTHING, db_column='gas_fkcategoriaGasto', db_comment='CategoriaGasto')  # Field name made lowercase.
    gas_fkdivisa = models.ForeignKey(TieDivisa, models.DO_NOTHING, db_column='gas_fkdivisa', db_comment='Divisa')
    gas_fktienda = models.ForeignKey('TieTienda', models.DO_NOTHING, db_column='gas_fktienda', db_comment='Tienda')
    gas_fecha = models.DateField(db_comment='Fecha')

    class Meta:
        managed = False
        db_table = 'tie_gasto'


class TieMarca(models.Model):
    mar_id = models.AutoField(primary_key=True, db_comment='Id')
    mar_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'tie_marca'


class TieMetodoPago(models.Model):
    metpag_id = models.AutoField(primary_key=True, db_comment='Id')
    metpag_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'tie_metodo_pago'


class TieOferta(models.Model):
    ofe_id = models.AutoField(primary_key=True, db_comment='Id')
    ofe_nombre = models.CharField(max_length=255, db_comment='Nombre')
    ofe_fechainicio = models.DateField(db_column='ofe_fechaInicio', db_comment='FechaInicio')  # Field name made lowercase.
    ofe_fechafin = models.DateField(db_column='ofe_fechaFin', db_comment='FechaFin')  # Field name made lowercase.
    ofe_motivo = models.CharField(max_length=255, db_comment='Motivo')
    ofe_fkproducto = models.ForeignKey('TieProducto', models.DO_NOTHING, db_column='ofe_fkproducto', db_comment='Producto')
    ofe_cantidadllevar = models.IntegerField(db_column='ofe_cantidadLlevar', db_comment='CantidadLlevar')  # Field name made lowercase.
    ofe_cantidadpagar = models.IntegerField(db_column='ofe_cantidadPagar', db_comment='CantidadPagar')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'tie_oferta'


class TiePaisOrigen(models.Model):
    paiori_id = models.AutoField(primary_key=True, db_comment='Id')
    paiori_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'tie_pais_origen'


class TieProducto(models.Model):
    pro_id = models.AutoField(primary_key=True, db_comment='Id')
    pro_nombre = models.CharField(max_length=255, db_comment='Nombre')
    pro_precio = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Precio')
    pro_fkcategoria = models.ForeignKey(TieCategoria, models.DO_NOTHING, db_column='pro_fkcategoria', db_comment='Categoria')
    pro_fkmarca = models.ForeignKey(TieMarca, models.DO_NOTHING, db_column='pro_fkmarca', db_comment='Marca')
    pro_fechacaducidad = models.DateField(db_column='pro_fechaCaducidad', db_comment='FechaCaducidad')  # Field name made lowercase.
    pro_informacionnutrimental = models.CharField(db_column='pro_informacionNutrimental', max_length=255, db_comment='InformacionNutrimental')  # Field name made lowercase.
    pro_fkunidadmedida = models.ForeignKey('TieUnidadMedida', models.DO_NOTHING, db_column='pro_fkunidadMedida', db_comment='UnidadMedida')  # Field name made lowercase.
    pro_cantidaduso = models.IntegerField(db_column='pro_cantidadUso', db_comment='CantidadUso')  # Field name made lowercase.
    pro_instruccion = models.CharField(max_length=255, db_comment='Instruccion')
    pro_fkpaisorigen = models.ForeignKey(TiePaisOrigen, models.DO_NOTHING, db_column='pro_fkpaisOrigen', db_comment='PaisOrigen')  # Field name made lowercase.
    pro_codigobarra = models.CharField(db_column='pro_codigoBarra', max_length=255, db_comment='CodigoBarra')  # Field name made lowercase.
    pro_fkcolor = models.ForeignKey(TieColor, models.DO_NOTHING, db_column='pro_fkcolor', db_comment='Color')

    class Meta:
        managed = False
        db_table = 'tie_producto'


class TieProductoProveedor(models.Model):
    propro_fkproducto = models.ForeignKey(TieProducto, models.DO_NOTHING, db_column='propro_fkproducto', db_comment='Producto')
    propro_fkproveedor = models.ForeignKey('TieProveedor', models.DO_NOTHING, db_column='propro_fkproveedor', db_comment='Proveedor')

    class Meta:
        managed = False
        db_table = 'tie_producto_proveedor'


class TieProveedor(models.Model):
    pro_id = models.AutoField(primary_key=True, db_comment='Id')
    pro_nombre = models.CharField(max_length=255, db_comment='Nombre')
    pro_empresa = models.CharField(max_length=255, db_comment='Empresa')
    pro_telefono = models.CharField(max_length=255, db_comment='Tel�fono')
    pro_correo = models.CharField(max_length=255, db_comment='Correo')
    pro_dirrecion = models.CharField(max_length=255, db_comment='Dirrecion')
    pro_apellidopaterno = models.CharField(db_column='pro_apellidoPaterno', max_length=255, db_comment='ApellidoPaterno')  # Field name made lowercase.
    pro_apellidomaterno = models.CharField(db_column='pro_apellidoMaterno', max_length=255, db_comment='ApellidoMaterno')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'tie_proveedor'


class TiePuesto(models.Model):
    pue_id = models.AutoField(primary_key=True, db_comment='Id')
    pue_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'tie_puesto'


class TieRebaja(models.Model):
    reb_id = models.AutoField(primary_key=True, db_comment='Id')
    reb_nombre = models.CharField(max_length=255, db_comment='Nombre')
    reb_porcentaje = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Porcentaje')
    reb_precioanterior = models.DecimalField(db_column='reb_precioAnterior', max_digits=12, decimal_places=2, db_comment='PrecioAnterior')  # Field name made lowercase.
    reb_precionuevo = models.DecimalField(db_column='reb_precioNuevo', max_digits=12, decimal_places=2, db_comment='PrecioNuevo')  # Field name made lowercase.
    reb_motivo = models.CharField(max_length=255, db_comment='Motivo')
    reb_fechainicio = models.DateField(db_column='reb_fechaInicio', db_comment='FechaInicio')  # Field name made lowercase.
    reb_fechafin = models.DateField(db_column='reb_fechaFin', db_comment='FechaFin')  # Field name made lowercase.
    reb_fkproducto = models.ForeignKey(TieProducto, models.DO_NOTHING, db_column='reb_fkproducto', db_comment='Producto')

    class Meta:
        managed = False
        db_table = 'tie_rebaja'


class TieTienda(models.Model):
    tie_id = models.AutoField(primary_key=True, db_comment='Id')
    tie_nombre = models.CharField(max_length=255, db_comment='Nombre')
    tie_totalcaja = models.DecimalField(db_column='tie_totalCaja', max_digits=12, decimal_places=2, db_comment='TotalCaja')  # Field name made lowercase.
    tie_horaapertura = models.DateTimeField(db_column='tie_horaApertura', db_comment='HoraApertura')  # Field name made lowercase.
    tie_horacierre = models.DateTimeField(db_column='tie_horaCierre', db_comment='HoraCierre')  # Field name made lowercase.
    tie_fkdireccion = models.ForeignKey(TieDireccion, models.DO_NOTHING, db_column='tie_fkdireccion', db_comment='Direcci�n')

    class Meta:
        managed = False
        db_table = 'tie_tienda'


class TieTiendaProducto(models.Model):
    tiepro_fktienda = models.ForeignKey(TieTienda, models.DO_NOTHING, db_column='tiepro_fktienda', db_comment='Tienda')
    tiepro_fkproducto = models.ForeignKey(TieProducto, models.DO_NOTHING, db_column='tiepro_fkproducto', db_comment='Producto')
    tiepro_existencia = models.IntegerField(db_comment='Existencia')

    class Meta:
        managed = False
        db_table = 'tie_tienda_producto'


class TieUnidadMedida(models.Model):
    unimed_id = models.AutoField(primary_key=True, db_comment='Id')
    unimed_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'tie_unidad_medida'


class TieVenta(models.Model):
    ven_id = models.AutoField(primary_key=True, db_comment='Id')
    ven_fecha = models.DateField(db_comment='Fecha')
    ven_total = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Total')
    ven_fkcliente = models.ForeignKey(TieCliente, models.DO_NOTHING, db_column='ven_fkcliente', db_comment='Cliente')
    ven_caja = models.CharField(max_length=255, db_comment='Caja')
    ven_fkempleado = models.ForeignKey(TieEmpleado, models.DO_NOTHING, db_column='ven_fkempleado', db_comment='Empleado')
    ven_folio = models.CharField(max_length=255, db_comment='Folio')
    ven_hora = models.DateTimeField(db_comment='Hora')
    ven_fktienda = models.ForeignKey(TieTienda, models.DO_NOTHING, db_column='ven_fktienda', db_comment='Tienda')
    ven_fkmetodopago = models.ForeignKey(TieMetodoPago, models.DO_NOTHING, db_column='ven_fkmetodoPago', db_comment='MetodoPago')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'tie_venta'
