# Dos competiciones de Kaggle

Trabajos de Aprendizaje Automático, en la Universidad de Almería. Hechos en equipo de dos; estos cuadernos recogen el proceso con mi parte en detalle, y en cada uno se indica qué hizo la otra persona.

| Cuaderno | Qué predice | Resultado |
| --- | --- | --- |
| [¿Fuma o no fuma?](fumadores/fuma_o_no_fuma.ipynb) | Si alguien fuma, a partir de una revisión médica | 0,894 de ROC AUC en validación cruzada |
| [La edad de un cangrejo](cangrejos/edad_de_un_cangrejo.ipynb) | La edad, a partir de medidas y peso | 1,294 de error medio con mi mezcla; 1,285 el mejor envío del equipo |

![Dos nubes de personas encontradas sin etiquetas](fumadores/figuras/dos_nubes.png)

## Ejecutarlos

Los datos son de las competiciones y no se incluyen. Con acceso a ellas, deja `train.csv` y `test.csv` en la carpeta `datos/` de cada cuaderno.

```bash
pip install -r requirements.txt
jupyter lab
```

El de los cangrejos necesita una GPU con CUDA para la red neuronal.

Diego Amador Talib · [redshenlong.com](https://redshenlong.com)
