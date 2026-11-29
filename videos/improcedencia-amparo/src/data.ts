export type Segmento = {
  inicio: number; // segundos
  fin: number; // segundos
  titulo: string;
  voz: string;
  nota?: string;
  casos?: string[];
};

export type Parte = {
  id: string;
  numero: number;
  fraccion: string;
  tema: string;
  segmentos: Segmento[];
};

export const TOTAL_PARTES = 5;
export const FPS = 30;
export const DURACION_GUION = 60; // segundos de narración
export const DURACION_CIERRE = 4; // segundos de tarjeta final

export const FUENTES = [
  'SCJN, Cuadernos de Jurisprudencia, “Supuestos selectos de improcedencia del juicio de amparo y sus características”, 2025.',
  "Ley de Amparo, texto vigente, última reforma DOF 16-10-2025.",
];

export const FIRMA = "Mtro. FOMM";

export const PARTES: Parte[] = [
  {
    id: "Parte1",
    numero: 1,
    fraccion: "Art. 61, fr. VII",
    tema: "Cuando el Congreso nombra, no hay amparo",
    segmentos: [
      {
        inicio: 0,
        fin: 9.5,
        titulo: "¿Puedes llevar ante un juez a quien eligió el Senado?",
        voz: "El Senado eligió a quien va a presidir la Comisión Nacional de los Derechos Humanos. ¿Lo puedes llevar ante un juez? No. Te explico por qué.",
      },
      {
        inicio: 9.5,
        fin: 22,
        titulo: "Si la Constitución lo deja decidir solo, no hay amparo",
        nota: "Facultad soberana: decide sin aprobación de otro poder",
        voz: "La ley le cierra la puerta al amparo cuando la Constitución le da al Congreso, o a un congreso local, el poder de decidir solo quién ocupa un cargo, sin pedirle permiso a nadie.",
      },
      {
        inicio: 22,
        fin: 40,
        titulo: "Un poder no se mete en las decisiones de otro",
        nota: "Elección del titular de la CNDH: todo el proceso queda fuera",
        casos: ["AR 614/2006", "QUE 3/2016", "CT 70/2010"],
        voz: "La razón es que un poder no debe meterse en las decisiones propias de otro. Por eso la Corte ha dicho que contra la elección del titular de la CNDH no cabe amparo, y que ese bloqueo cubre todo el proceso, desde la convocatoria hasta el voto final.",
      },
      {
        inicio: 40,
        fin: 51,
        titulo: "El límite: si necesita el visto bueno de otro poder",
        nota: "Ahí el amparo sí puede proceder",
        casos: ["AR 320/2000"],
        voz: "Hay un límite. Si la decisión de un congreso local necesita la aprobación del gobernador o de los jueces, ya no la toma solo, y entonces el amparo sí puede proceder.",
      },
      {
        inicio: 51,
        fin: 60,
        titulo: "¿Y si te quieren quitar el cargo?",
        nota: "Siguiente: Parte 2",
        voz: "Hay un terreno donde la Corte sí abrió la puerta: cuando el Congreso te quiere quitar el cargo. Lo vemos en la Parte 2.",
      },
    ],
  },
  {
    id: "Parte2",
    numero: 2,
    fraccion: "Art. 61, fr. VII",
    tema: "Juicio político y desafuero: aquí el amparo sí entra",
    segmentos: [
      {
        inicio: 0,
        fin: 11,
        titulo: "¿Amparo contra un juicio político?",
        nota: "Antes: no. Hoy: sí.",
        voz: "¿Un funcionario puede usar el amparo mientras un congreso intenta quitarle el cargo o el fuero? Durante años la Corte dijo que no. Hoy dice que sí.",
      },
      {
        inicio: 11,
        fin: 20,
        titulo: "Año 2000: nada se podía combatir",
        nota: "Ni siquiera los actos de trámite",
        casos: ["AR 1000/2000"],
        voz: "En el año 2000 la Corte sostuvo que ningún acto de esos procesos se podía combatir, ni siquiera los de puro trámite.",
      },
      {
        inicio: 20,
        fin: 40,
        titulo: "2019: lo que pasa durante el proceso, sí",
        nota: "Solo la decisión final queda fuera. Si hay duda, se admite. Desde 2022, igual en el desafuero.",
        casos: ["AR 258/2019", "QUE 33/2021"],
        voz: "En 2019 cambió de rumbo. Resolvió que los actos que ocurren durante el juicio político sí se pueden llevar a amparo, y que solo la decisión final queda fuera. También ordenó que, si el juez tiene duda, admita la demanda. En 2022 aplicó la misma regla al desafuero.",
      },
      {
        inicio: 40,
        fin: 54,
        titulo: "¿Tu denuncia fue ignorada?",
        nota: "Negarse a tramitarla no es una decisión soberana",
        casos: ["CT 364/2012"],
        voz: "Esto también te sirve como ciudadano. Si presentaste una denuncia de juicio político y el congreso la ignora o la rechaza sin estudiarla, puedes acudir al amparo, porque esa negativa no es una decisión soberana.",
      },
      {
        inicio: 54,
        fin: 60,
        titulo: "¿Y una ley que la Corte ya anuló?",
        nota: "Siguiente: Parte 3",
        voz: "¿Y si te aplican una ley que la Corte ya declaró inválida? Parte 3.",
      },
    ],
  },
  {
    id: "Parte3",
    numero: 3,
    fraccion: "Art. 61, fr. VIII",
    tema: "Te aplicaron una ley que la Corte ya anuló",
    segmentos: [
      {
        inicio: 0,
        fin: 8.5,
        titulo: "Te aplicaron una ley que la Corte ya anuló",
        voz: "La Corte ya declaró inválida una ley para todo el país, y aun así una autoridad te la aplica. ¿Qué haces?",
      },
      {
        inicio: 8.5,
        fin: 19,
        titulo: "No ataques la ley: ya salió del sistema",
        nota: "Declaratoria general de inconstitucionalidad",
        voz: "Primero, no ataques la ley. Esa ley ya salió del sistema, y por eso la Ley de Amparo dice que el amparo contra ella no procede.",
      },
      {
        inicio: 19,
        fin: 39.5,
        titulo: "Ataca el acto que te la aplicó",
        nota: "Denuncia ante juez federal (art. 210) o amparo indirecto. Tú eliges.",
        casos: ["RI 47/2023", "CC 136/2022"],
        voz: "Lo que vas a combatir es el acto de la autoridad que te la aplicó, y tienes dos caminos. El primero es una denuncia ante un juez federal para que ordene dejar sin efecto ese acto. El segundo es un amparo contra ese mismo acto. La Corte resolvió que tú eliges cuál.",
      },
      {
        inicio: 39.5,
        fin: 55,
        titulo: "La ventaja del amparo: detener el acto",
        nota: "Suspensión mientras se resuelve",
        voz: "El amparo tiene una ventaja: puedes pedir que se detenga el acto mientras se resuelve. La Corte dijo que negarte esa protección te dejaría en peor situación que a quien impugna una ley que todavía nadie ha anulado.",
      },
      {
        inicio: 55,
        fin: 60,
        titulo: "¿Perdiste un amparo?",
        nota: "Siguiente: Parte 4",
        voz: "¿Y si perdiste un amparo? ¿Puedes promover otro contra el juez? Parte 4.",
      },
    ],
  },
  {
    id: "Parte4",
    numero: 4,
    fraccion: "Art. 61, fr. IX",
    tema: "Amparo contra amparo: la regla",
    segmentos: [
      {
        inicio: 0,
        fin: 9.5,
        titulo: "¿Amparo contra el juez que te negó el amparo?",
        voz: "Perdiste tu amparo y crees que el juez se equivocó. ¿Puedes promover otro amparo contra él? No. Y hay una buena razón.",
      },
      {
        inicio: 9.5,
        fin: 24,
        titulo: "Si se permitiera, ningún caso terminaría",
        nota: "Amparo sobre amparo, sin fin",
        casos: ["AR 1289/1998", "AR 905/1999"],
        voz: "La ley prohíbe el amparo contra lo que se resuelve dentro de otro amparo. Si se permitiera, cada sentencia daría pie a un juicio nuevo, y ese a otro más. Ningún caso terminaría nunca.",
      },
      {
        inicio: 24,
        fin: 36.5,
        titulo: "Abarca todo lo que pasa en ese juicio",
        nota: "Sentencia, suspensión, trámites intermedios y lo posterior",
        casos: ["RR 125/2003"],
        voz: "La regla cubre todo lo que pasa en ese juicio: la sentencia, la decisión de detener o no el acto, cualquier trámite intermedio y lo que se resuelva después.",
      },
      {
        inicio: 36.5,
        fin: 52.5,
        titulo: "Para corregir al juez: los recursos",
        nota: "La revisión, dentro del mismo juicio",
        casos: ["ADR 6179/2014"],
        voz: "¿Eso te deja sin defensa? No. Dentro del mismo juicio hay recursos, como la revisión, para que otro tribunal corrija al juez. La Corte confirmó que esta regla es válida y no viola tu derecho a la justicia.",
      },
      {
        inicio: 52.5,
        fin: 60,
        titulo: "Pero hay excepciones",
        nota: "Siguiente: Parte 5",
        voz: "Pero hay casos en que sí puedes volver al amparo. Te los cuento en la Parte 5.",
      },
    ],
  },
  {
    id: "Parte5",
    numero: 5,
    fraccion: "Art. 61, fr. IX",
    tema: "Cuándo sí puedes volver al amparo",
    segmentos: [
      {
        inicio: 0,
        fin: 9.5,
        titulo: "Ganaste tu amparo y otra vez te perjudican",
        voz: "Ganaste tu amparo. La autoridad emitió una nueva resolución y otra vez te perjudica. ¿Ya no puedes hacer nada? Sí puedes, en estos casos.",
      },
      {
        inicio: 9.5,
        fin: 31,
        titulo: "1. Si la autoridad quedó libre para decidir",
        nota: "Lo nuevo se impugna. Lo que solo repitió, no.",
        casos: ["CT 41/2006", "CT 40/2012"],
        voz: "Si la sentencia dejó a la autoridad libre para decidir de nuevo, lo nuevo que decida es un acto distinto y lo puedes impugnar. Lo que solo repitió sin cambios ya no, porque no lo combatiste la primera vez. Tampoco pueden rechazarte de entrada: el juez tiene que revisar qué ordenó la primera sentencia.",
      },
      {
        inicio: 31,
        fin: 42,
        titulo: "2. Si te aplicaron una ley que no pudiste impugnar",
        nota: "Procede un nuevo amparo",
        casos: ["AR 2827/1997"],
        voz: "Si al cumplir la sentencia te aplicaron una ley que nunca tuviste oportunidad de impugnar, por ejemplo porque tú no promoviste el primer amparo, puedes promover uno nuevo.",
      },
      {
        inicio: 42,
        fin: 55,
        titulo: "3. Si te perjudica la propia Ley de Amparo",
        nota: "Se combate en la revisión de ese mismo juicio",
        casos: ["RR 130/2011"],
        voz: "Si lo que te perjudica es una regla de la propia Ley de Amparo, la combates en la revisión de ese mismo juicio. Si no lo haces ahí, ya no podrás después.",
      },
      {
        inicio: 55,
        fin: 60,
        titulo: "Conocer las reglas te abre puertas",
        nota: "Fin de la serie",
        voz: "El amparo tiene reglas, pero conocerlas te abre puertas. Fin de la serie.",
      },
    ],
  },
];
