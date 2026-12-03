# Examen Interciclo Sistemas Distribuidos

## Ejecución de la aplicación

Desde la carpeta raíz del proyecto ejecutar:

```bash
docker compose up --build
```

Este comando construye las imágenes y levanta ambos servicios.

ejecutar los contenedores en segundo plano:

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

Si el servicio entrada intenta conectarse a `localhost` para llamar a procesador, la comunicación puede fallar porque cada contenedor tiene su propio entorno de red.

Dentro del contenedor entrada, `localhost` representa al propio contenedor entrada, no al contenedor Procesador.

Por lo tanto, si entrada intenta acceder a `http://localhost:8001`, buscará el servicio en su propio contenedor.

La solución que pienso yo es utilizar el nombre del servicio definido en docker compose como dirección de comunicación:

```text
http://procesador:8001
```

## 12. Conclusión

Aunque tuve algunos problemas con la ejecucion desarrolle una aplicacion distribuida con dos servicios http separados. El servicio de entrada recibe las solicitudes de los clientes y da el calculo al otro servicio que es el procesador mediante la red interna de docker.
