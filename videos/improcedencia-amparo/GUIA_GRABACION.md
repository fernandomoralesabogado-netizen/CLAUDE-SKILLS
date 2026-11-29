# Guía de grabación

Serie: Improcedencia del amparo (5 partes). Autor: Mtro. FOMM.

Cada parte dura 60 segundos de narración, más 4 segundos de cierre con fuentes y sin voz. Los textos en pantalla y los subtítulos cambian en los segundos que se indican. Si lees a ese ritmo (unas 2.5 palabras por segundo, el paso de una conversación tranquila), tu voz queda sincronizada.

Recomendaciones: graba en un cuarto sin eco, con el teléfono a unos 20 cm de la boca. Un archivo por parte, sin silencio largo al inicio.

Nombres de archivo: `parte1.mp3` a `parte5.mp3` (también sirven .wav o .m4a).

## Parte 1 de 5. Cuando el Congreso nombra, no hay amparo

**0:00 a 0:09.5.** El Senado eligió a quien va a presidir la Comisión Nacional de los Derechos Humanos. ¿Lo puedes llevar ante un juez? No. Te explico por qué.

**0:09.5 a 0:22.** La ley le cierra la puerta al amparo cuando la Constitución le da al Congreso, o a un congreso local, el poder de decidir solo quién ocupa un cargo, sin pedirle permiso a nadie.

**0:22 a 0:40.** La razón es que un poder no debe meterse en las decisiones propias de otro. Por eso la Corte ha dicho que contra la elección del titular de la CNDH no cabe amparo, y que ese bloqueo cubre todo el proceso, desde la convocatoria hasta el voto final.

**0:40 a 0:51.** Hay un límite. Si la decisión de un congreso local necesita la aprobación del gobernador o de los jueces, ya no la toma solo, y entonces el amparo sí puede proceder.

**0:51 a 1:00.** Hay un terreno donde la Corte sí abrió la puerta: cuando el Congreso te quiere quitar el cargo. Lo vemos en la Parte 2.

## Parte 2 de 5. Juicio político y desafuero: aquí el amparo sí entra

**0:00 a 0:11.** ¿Un funcionario puede usar el amparo mientras un congreso intenta quitarle el cargo o el fuero? Durante años la Corte dijo que no. Hoy dice que sí.

**0:11 a 0:20.** En el año 2000 la Corte sostuvo que ningún acto de esos procesos se podía combatir, ni siquiera los de puro trámite.

**0:20 a 0:40.** En 2019 cambió de rumbo. Resolvió que los actos que ocurren durante el juicio político sí se pueden llevar a amparo, y que solo la decisión final queda fuera. También ordenó que, si el juez tiene duda, admita la demanda. En 2022 aplicó la misma regla al desafuero.

**0:40 a 0:54.** Esto también te sirve como ciudadano. Si presentaste una denuncia de juicio político y el congreso la ignora o la rechaza sin estudiarla, puedes acudir al amparo, porque esa negativa no es una decisión soberana.

**0:54 a 1:00.** ¿Y si te aplican una ley que la Corte ya declaró inválida? Parte 3.

## Parte 3 de 5. Te aplicaron una ley que la Corte ya anuló

**0:00 a 0:08.5.** La Corte ya declaró inválida una ley para todo el país, y aun así una autoridad te la aplica. ¿Qué haces?

**0:08.5 a 0:19.** Primero, no ataques la ley. Esa ley ya salió del sistema, y por eso la Ley de Amparo dice que el amparo contra ella no procede.

**0:19 a 0:39.5.** Lo que vas a combatir es el acto de la autoridad que te la aplicó, y tienes dos caminos. El primero es una denuncia ante un juez federal para que ordene dejar sin efecto ese acto. El segundo es un amparo contra ese mismo acto. La Corte resolvió que tú eliges cuál.

**0:39.5 a 0:55.** El amparo tiene una ventaja: puedes pedir que se detenga el acto mientras se resuelve. La Corte dijo que negarte esa protección te dejaría en peor situación que a quien impugna una ley que todavía nadie ha anulado.

**0:55 a 1:00.** ¿Y si perdiste un amparo? ¿Puedes promover otro contra el juez? Parte 4.

## Parte 4 de 5. Amparo contra amparo: la regla

**0:00 a 0:09.5.** Perdiste tu amparo y crees que el juez se equivocó. ¿Puedes promover otro amparo contra él? No. Y hay una buena razón.

**0:09.5 a 0:24.** La ley prohíbe el amparo contra lo que se resuelve dentro de otro amparo. Si se permitiera, cada sentencia daría pie a un juicio nuevo, y ese a otro más. Ningún caso terminaría nunca.

**0:24 a 0:36.5.** La regla cubre todo lo que pasa en ese juicio: la sentencia, la decisión de detener o no el acto, cualquier trámite intermedio y lo que se resuelva después.

**0:36.5 a 0:52.5.** ¿Eso te deja sin defensa? No. Dentro del mismo juicio hay recursos, como la revisión, para que otro tribunal corrija al juez. La Corte confirmó que esta regla es válida y no viola tu derecho a la justicia.

**0:52.5 a 1:00.** Pero hay casos en que sí puedes volver al amparo. Te los cuento en la Parte 5.

## Parte 5 de 5. Cuándo sí puedes volver al amparo

**0:00 a 0:09.5.** Ganaste tu amparo. La autoridad emitió una nueva resolución y otra vez te perjudica. ¿Ya no puedes hacer nada? Sí puedes, en estos casos.

**0:09.5 a 0:31.** Si la sentencia dejó a la autoridad libre para decidir de nuevo, lo nuevo que decida es un acto distinto y lo puedes impugnar. Lo que solo repitió sin cambios ya no, porque no lo combatiste la primera vez. Tampoco pueden rechazarte de entrada: el juez tiene que revisar qué ordenó la primera sentencia.

**0:31 a 0:42.** Si al cumplir la sentencia te aplicaron una ley que nunca tuviste oportunidad de impugnar, por ejemplo porque tú no promoviste el primer amparo, puedes promover uno nuevo.

**0:42 a 0:55.** Si lo que te perjudica es una regla de la propia Ley de Amparo, la combates en la revisión de ese mismo juicio. Si no lo haces ahí, ya no podrás después.

**0:55 a 1:00.** El amparo tiene reglas, pero conocerlas te abre puertas. Fin de la serie.

## Cómo integrar la voz

1. Copia los audios en `public/voz/`.
2. Ejecuta `npm install` (solo la primera vez) y después `npm run render`. Para una sola parte: `node render.mjs 3`.
3. Los videos quedan en `salida/`.

Para cambiar tiempos o textos, edita `src/data.ts` y revisa el resultado en vivo con `npm run studio`.
