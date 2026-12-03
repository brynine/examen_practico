# Examen Interciclo Sistemas Distribuidos

## Ejecución de la aplicación

Desde la carpeta raíz del proyecto ejecutar:

```bash
docker compose up --build
```

Este comando construye las imágenes y levanta ambos servicios.

Para ejecutar los contenedores en segundo plano:

```bash
docker compose up --build -d
```

## Verificar los contenedores

Ejecutar:

```bash
docker compose ps
```

## Probar la aplicación

La dirección del servicio Entrada es:

```text
http://localhost:8000
```

Para calcular el subtotal se utiliza el endpoint:

```text
POST /subtotal
```

Ejemplo de solicitud:

```json
{
  "cantidad": 3,
  "precio_unitario": 4
}
```


### Repetir la prueba con otros valores

Se pueden cambiar los valores del JSON.

Por ejemplo:

```powershell
Invoke-RestMethod `
  -Uri "http://localhost:8000/subtotal" `
  -Method POST `
  -ContentType "application/json" `
  -Body '{"cantidad":5,"precio_unitario":10}'
```

Resultado esperado:

```json
{
  "cantidad": 5,
  "precio_unitario": 10,
  "subtotal": 50
}
```

## 9. Consultar el estado de los servicios

Entrada:

```text
http://localhost:8000/salud
```

## 10. Detener la aplicación

Para detener y eliminar los contenedores y la red:

```bash
docker compose down
```

Para volver a ejecutar la aplicación:

```bash
docker compose up --build -d
```

## 11. Análisis: problema de utilizar localhost

Si el servicio Entrada intenta conectarse a `localhost` para llamar a Procesador, la comunicación puede fallar porque cada contenedor tiene su propio entorno de red.

Dentro del contenedor Entrada, `localhost` representa al propio contenedor Entrada, no al contenedor Procesador.

Por tanto, si Entrada intenta acceder a `http://localhost:8001`, buscará el servicio en su propio contenedor.

La solución es utilizar el nombre del servicio definido en Docker Compose como dirección de comunicación:

```text
http://procesador:8001
```

Docker Compose proporciona resolución de nombres entre los contenedores conectados a la misma red. De esta manera, Entrada puede encontrar a Procesador sin necesitar publicar su puerto en el computador.

## 12. Conclusión

Se desarrolló una aplicación distribuida mínima con dos servicios HTTP independientes. El servicio Entrada recibe las solicitudes de los clientes y delega el cálculo al servicio Procesador mediante la red interna de Docker Compose.

La solución permite ejecutar ambos servicios mediante un solo comando, mantener aislado el servicio interno y obtener correctamente el subtotal de un pedido.