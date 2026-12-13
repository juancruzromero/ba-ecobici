# 0001 · Garage como object storage compatible con S3

- **Estado:** aceptado
- **Fecha:** 2026-11-28
- **Decisión relacionada:** plan, sección "Object storage"

## 🧭 Contexto

El proyecto necesita un object storage compatible con S3 para la capa `landing` (archivos crudos e inmutables) y, más adelante, para los artefactos de MLflow. Tiene que correr en una laptop con Docker, en arm64 y amd64, ser liviano y poder reemplazarse por S3 de AWS sin cambiar código.

La opción habitual era MinIO, pero la edición community dejó de publicar imágenes Docker y binarios en octubre de 2025 y pasó a modo mantenimiento en diciembre de 2025: solo se distribuye como código fuente y no recibe funcionalidades nuevas.

## 🔀 Opciones consideradas

1. **MinIO (última imagen publicada o compilada a mano):** ✅ el más conocido, compatible con casi todo · ❌ sin actualizaciones de seguridad garantizadas; compilarlo agrega mantenimiento.
2. **Garage v2.6.0:** ✅ liviano (imagen de ~94 MB, un binario estático), mantenido activamente, modo single-node que crea la clave y el bucket desde variables de entorno · ❌ no implementa todo S3 (por ejemplo, versionado de objetos), imagen sin shell.
3. **SeaweedFS:** ✅ maduro, licencia Apache 2.0 · ❌ más piezas (master, volume, filer) y crear buckets requiere comandos aparte.
4. **RustFS:** ✅ reemplazo directo de MinIO, licencia Apache 2.0 · ❌ proyecto joven.

## ✅ Decisión

Elegimos **Garage v2.6.0** en modo `--single-node --default-bucket`, porque es la opción más liviana y se configura sola desde variables de entorno: `make up` deja el bucket `landing` listo sin scripts extra. Las funciones de S3 que no implementa no hacen falta para este proyecto.

## 📈 Consecuencias

- 👍 El código habla protocolo S3 con direccionamiento por path: pasar a S3 de AWS es cambiar endpoint y credenciales.
- 👍 Se verificó que la clave y el bucket persisten al reiniciar el contenedor.
- 👎 La imagen no tiene shell: el healthcheck usa el propio binario (`/garage status`).
- 👎 Sin replicación: un solo nodo, adecuado para desarrollo y una vitrina, no para datos críticos.
- 🔁 Revisar si hace falta una función de S3 que Garage no soporte, o al decidir el deploy (F9).
