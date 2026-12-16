-- =====================================================================
-- BASE DE ENTREGA MINVIVIENDA — Tabla única para SQL Server
-- Fuente: 2026-03_18_Base_Entrega_Minvivienda.xlsx (Gestor Catastral)
-- Nomenclatura: estándar Riodata
--
-- Ejecutar conectado a la base de destino: este script no crea ni
-- cambia de base. No borra nada: si la tabla ya existe, no hace nada.
--
-- Cada registro es un PROPIETARIO de un PREDIO. Un predio con varios
-- propietarios aparece varias veces con los mismos valor y áreas.
-- =====================================================================

IF OBJECT_ID('dbo.PLN001017', 'U') IS NULL
BEGIN

  -- PLN001017 · PredioPropietario
  CREATE TABLE dbo.PLN001017 (
    idregistro             INT           NOT NULL, -- Consecutivo; NO viene en el archivo, lo asigna la app
    idnitentidad           VARCHAR(15)   NOT NULL, -- Entidad
    nmentidad              VARCHAR(100)  NOT NULL, -- Nombre Entidad
    cdtipodocumento        VARCHAR(2)    NOT NULL, -- Tipo Documento
    iddocumentopropietario VARCHAR(20)   NOT NULL, -- Documento Propietario (DATO PERSONAL)
    nmapellidopropietario  VARCHAR(150)  NULL,     -- Apellido Propietario (DATO PERSONAL)
    nmnombrepropietario    VARCHAR(150)  NULL,     -- Nombre Propietario (DATO PERSONAL)
    idcedulacatastral      VARCHAR(30)   NOT NULL, -- Cédula Catastral
    idmatricula            VARCHAR(20)   NULL,     -- Matrícula, tal como viene
    txdireccioninmueble    VARCHAR(255)  NULL,     -- Dirección del Inmueble
    cddepartamentoinmueble VARCHAR(2)    NOT NULL, -- Departamento Inmueble
    cdmunicipioinmueble    VARCHAR(3)    NOT NULL, -- Municipio Inmueble, sin el departamento
    dtfechaescritura       DATE          NULL,     -- Fecha de Escritura
    nrescritura            INT           NULL,     -- Número de Escritura
    cdtipouso              VARCHAR(2)    NOT NULL, -- Tipo de Uso
    cddestinoeconomico     VARCHAR(2)    NOT NULL, -- Destino Económico
    mnvalorinmueble        DECIMAL(15,2) NOT NULL, -- Valor del Inmueble
    qtareaterreno          DECIMAL(15,2) NOT NULL, -- Área de Terreno
    qtareaconstruida       DECIMAL(15,2) NOT NULL, -- Área Construida
    qtproindiviso          DECIMAL(9,6)  NOT NULL, -- Proindiviso: porcentaje de propiedad, 0 a 100
    txdescripcion          VARCHAR(255)  NULL,     -- Descripción

    CONSTRAINT pk_pln001017 PRIMARY KEY (idregistro),
    CONSTRAINT ck_pln001017_valor CHECK (mnvalorinmueble >= 0),
    CONSTRAINT ck_pln001017_areas CHECK (qtareaterreno >= 0 AND qtareaconstruida >= 0),
    CONSTRAINT ck_pln001017_proindiviso CHECK (qtproindiviso BETWEEN 0 AND 100)
  );

  CREATE INDEX ix_pln001017_predio ON dbo.PLN001017 (idcedulacatastral, idmatricula);
  CREATE INDEX ix_pln001017_documento ON dbo.PLN001017 (iddocumentopropietario);

END
ELSE
  PRINT 'La tabla PLN001017 ya existe. No se ejecuta nada.';
