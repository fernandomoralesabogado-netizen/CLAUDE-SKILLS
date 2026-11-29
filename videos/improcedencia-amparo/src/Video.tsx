import React from "react";
import {
  AbsoluteFill,
  Audio,
  interpolate,
  Sequence,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import {
  DURACION_GUION,
  FIRMA,
  FUENTES,
  Parte,
  Segmento,
  TOTAL_PARTES,
} from "./data";

const C = {
  fondo: "#0B1626",
  fondo2: "#13243B",
  texto: "#F3EEE4",
  tenue: "#9AA8BA",
  oro: "#D4A93C",
  oroSuave: "rgba(212,169,60,0.14)",
  linea: "rgba(243,238,228,0.14)",
};

export const FontFaces: React.FC = () => (
  <style>{`
    @font-face { font-family: 'InterLocal'; font-weight: 500; src: url('${staticFile("fonts/Inter-Medium.otf")}'); }
    @font-face { font-family: 'InterLocal'; font-weight: 600; src: url('${staticFile("fonts/Inter-SemiBold.otf")}'); }
    @font-face { font-family: 'InterLocal'; font-weight: 700; src: url('${staticFile("fonts/Inter-Bold.otf")}'); }
    @font-face { font-family: 'InterDisplayLocal'; font-weight: 800; src: url('${staticFile("fonts/InterDisplay-ExtraBold.otf")}'); }
    @font-face { font-family: 'InterDisplayLocal'; font-weight: 900; src: url('${staticFile("fonts/InterDisplay-Black.otf")}'); }
  `}</style>
);

const SANS = "'InterLocal', Inter, sans-serif";
const DISPLAY = "'InterDisplayLocal', 'Inter Display', Inter, sans-serif";

// Divide la narración en bloques cortos de subtítulo.
const dividir = (texto: string): string[] => {
  const palabras = texto.split(/\s+/);
  const bloques: string[] = [];
  let actual: string[] = [];
  for (const p of palabras) {
    actual.push(p);
    const largo = actual.join(" ").length;
    const corte = /[.,:;?¿!]$/.test(p);
    if (largo >= 34 || (corte && largo >= 16)) {
      bloques.push(actual.join(" "));
      actual = [];
    }
  }
  if (actual.length) bloques.push(actual.join(" "));
  return bloques;
};

const Fondo: React.FC<{ fraccion: string }> = ({ fraccion }) => {
  const frame = useCurrentFrame();
  const x = 50 + Math.sin(frame / 140) * 18;
  const y = 30 + Math.cos(frame / 170) * 10;
  const numeral = fraccion.split("fr. ")[1] ?? "";
  return (
    <AbsoluteFill
      style={{
        background: `radial-gradient(circle at ${x}% ${y}%, ${C.fondo2} 0%, ${C.fondo} 62%)`,
      }}
    >
      <div
        style={{
          position: "absolute",
          right: -40,
          bottom: 380,
          fontFamily: DISPLAY,
          fontWeight: 900,
          fontSize: 560,
          lineHeight: 1,
          color: "transparent",
          WebkitTextStroke: `3px ${C.linea}`,
          letterSpacing: -20,
        }}
      >
        {numeral}
      </div>
    </AbsoluteFill>
  );
};

const Encabezado: React.FC<{ parte: Parte }> = ({ parte }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const entrada = spring({ frame, fps, config: { damping: 200 } });
  const progreso = Math.min(1, frame / (DURACION_GUION * fps));
  return (
    <div
      style={{
        position: "absolute",
        top: 150,
        left: 72,
        right: 72,
        opacity: entrada,
        transform: `translateY(${(1 - entrada) * -20}px)`,
      }}
    >
      <div
        style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
        }}
      >
        <div
          style={{
            fontFamily: SANS,
            fontWeight: 700,
            fontSize: 38,
            letterSpacing: 6,
            color: C.oro,
          }}
        >
          PARTE {parte.numero} DE {TOTAL_PARTES}
        </div>
        <div
          style={{
            fontFamily: SANS,
            fontWeight: 600,
            fontSize: 32,
            color: C.texto,
            border: `2px solid ${C.oro}`,
            borderRadius: 999,
            padding: "10px 26px",
          }}
        >
          {parte.fraccion}
        </div>
      </div>
      <div
        style={{
          marginTop: 22,
          fontFamily: SANS,
          fontWeight: 500,
          fontSize: 30,
          color: C.tenue,
        }}
      >
        Improcedencia del amparo · {parte.tema}
      </div>
      <div
        style={{
          marginTop: 26,
          height: 6,
          borderRadius: 3,
          background: C.linea,
          overflow: "hidden",
        }}
      >
        <div
          style={{
            width: `${progreso * 100}%`,
            height: "100%",
            background: C.oro,
          }}
        />
      </div>
    </div>
  );
};

const Bloque: React.FC<{ seg: Segmento; esGancho: boolean }> = ({
  seg,
  esGancho,
}) => {
  const frame = useCurrentFrame(); // relativo al segmento
  const { fps } = useVideoConfig();
  const dur = (seg.fin - seg.inicio) * fps;
  const salida = interpolate(frame, [dur - 10, dur], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const t = spring({ frame, fps, config: { damping: 16, stiffness: 120 } });
  const n = spring({
    frame: frame - 12,
    fps,
    config: { damping: 200 },
  });
  const largo = seg.titulo.length;
  const tam = esGancho
    ? largo > 44
      ? 104
      : 122
    : largo > 44
      ? 86
      : 100;

  return (
    <AbsoluteFill style={{ opacity: salida }}>
      <div
        style={{
          position: "absolute",
          top: esGancho ? 480 : 520,
          left: 72,
          right: 72,
        }}
      >
        {esGancho && (
          <div
            style={{
              width: 120,
              height: 10,
              background: C.oro,
              marginBottom: 40,
              transform: `scaleX(${t})`,
              transformOrigin: "left",
            }}
          />
        )}
        <div
          style={{
            fontFamily: DISPLAY,
            fontWeight: esGancho ? 900 : 800,
            fontSize: tam,
            lineHeight: 1.04,
            letterSpacing: -2,
            color: C.texto,
            opacity: t,
            transform: `translateY(${(1 - t) * 60}px)`,
            textWrap: "balance",
          }}
        >
          {seg.titulo}
        </div>

        {seg.nota && (
          <div
            style={{
              marginTop: 54,
              opacity: n,
              transform: `translateX(${(1 - n) * -40}px)`,
              borderLeft: `8px solid ${C.oro}`,
              background: C.oroSuave,
              padding: "26px 32px",
              fontFamily: SANS,
              fontWeight: 600,
              fontSize: 44,
              lineHeight: 1.25,
              color: C.texto,
            }}
          >
            {seg.nota}
          </div>
        )}

        {seg.casos && (
          <div
            style={{
              marginTop: 34,
              display: "flex",
              flexWrap: "wrap",
              gap: 16,
            }}
          >
            {seg.casos.map((c, i) => {
              const k = spring({
                frame: frame - 24 - i * 6,
                fps,
                config: { damping: 200 },
              });
              return (
                <div
                  key={c}
                  style={{
                    opacity: k,
                    transform: `translateY(${(1 - k) * 16}px)`,
                    fontFamily: SANS,
                    fontWeight: 600,
                    fontSize: 32,
                    color: C.tenue,
                    border: `2px solid ${C.linea}`,
                    borderRadius: 12,
                    padding: "10px 20px",
                  }}
                >
                  SCJN · {c}
                </div>
              );
            })}
          </div>
        )}
      </div>
    </AbsoluteFill>
  );
};

const Subtitulos: React.FC<{ seg: Segmento }> = ({ seg }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const bloques = dividir(seg.voz);
  const total = bloques.reduce((a, b) => a + b.length, 0);
  const dur = (seg.fin - seg.inicio) * fps;
  let acumulado = 0;
  const tramos = bloques.map((b) => {
    const ini = (acumulado / total) * dur;
    acumulado += b.length;
    return { b, ini, fin: (acumulado / total) * dur };
  });
  const activo = tramos.find((t) => frame >= t.ini && frame < t.fin);
  if (!activo) return null;
  const local = frame - activo.ini;
  const o = interpolate(local, [0, 4], [0, 1], { extrapolateRight: "clamp" });
  return (
    <div
      style={{
        position: "absolute",
        left: 80,
        right: 80,
        bottom: 400,
        textAlign: "center",
        textWrap: "balance",
      }}
    >
      <span
        style={{
          display: "inline",
          fontFamily: SANS,
          fontWeight: 700,
          fontSize: 52,
          lineHeight: 1.45,
          color: "#0B1626",
          background: C.texto,
          padding: "6px 18px",
          borderRadius: 10,
          boxDecorationBreak: "clone",
          WebkitBoxDecorationBreak: "clone",
          opacity: o,
        }}
      >
        {activo.b}
      </span>
    </div>
  );
};

const Cierre: React.FC<{ parte: Parte }> = ({ parte }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const e = spring({ frame, fps, config: { damping: 200 } });
  return (
    <AbsoluteFill
      style={{
        background: C.fondo,
        opacity: e,
        padding: "0 80px",
        justifyContent: "center",
      }}
    >
      <div
        style={{
          fontFamily: SANS,
          fontWeight: 700,
          fontSize: 36,
          letterSpacing: 6,
          color: C.oro,
        }}
      >
        PARTE {parte.numero} DE {TOTAL_PARTES} · {parte.fraccion.toUpperCase()}
      </div>
      <div
        style={{
          marginTop: 30,
          fontFamily: DISPLAY,
          fontWeight: 800,
          fontSize: 84,
          lineHeight: 1.05,
          color: C.texto,
        }}
      >
        {parte.tema}
      </div>
      <div style={{ height: 4, background: C.linea, margin: "60px 0" }} />
      <div
        style={{
          fontFamily: SANS,
          fontWeight: 700,
          fontSize: 34,
          color: C.tenue,
          letterSpacing: 4,
        }}
      >
        FUENTES
      </div>
      {FUENTES.map((f) => (
        <div
          key={f}
          style={{
            marginTop: 20,
            fontFamily: SANS,
            fontWeight: 500,
            fontSize: 36,
            lineHeight: 1.35,
            color: C.texto,
          }}
        >
          {f}
        </div>
      ))}
      <div
        style={{
          marginTop: 90,
          fontFamily: DISPLAY,
          fontWeight: 800,
          fontSize: 60,
          color: C.oro,
        }}
      >
        {FIRMA}
      </div>
    </AbsoluteFill>
  );
};

export type VideoProps = { parte: Parte; audio: string | null };

export const VideoParte: React.FC<VideoProps> = ({ parte, audio }) => {
  const { fps } = useVideoConfig();
  const finGuion = DURACION_GUION * fps;
  return (
    <AbsoluteFill style={{ background: C.fondo }}>
      <FontFaces />
      {audio && <Audio src={staticFile(audio)} />}
      <Sequence durationInFrames={finGuion}>
        <Fondo fraccion={parte.fraccion} />
        <Encabezado parte={parte} />
        {parte.segmentos.map((s, i) => (
          <Sequence
            key={i}
            from={Math.round(s.inicio * fps)}
            durationInFrames={Math.round((s.fin - s.inicio) * fps)}
          >
            <Bloque seg={s} esGancho={i === 0} />
            <Subtitulos seg={s} />
          </Sequence>
        ))}
      </Sequence>
      <Sequence from={finGuion}>
        <Cierre parte={parte} />
      </Sequence>
    </AbsoluteFill>
  );
};
