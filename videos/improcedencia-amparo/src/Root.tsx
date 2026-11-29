import React from "react";
import { Composition } from "remotion";
import { DURACION_CIERRE, DURACION_GUION, FPS, PARTES } from "./data";
import { VideoParte, VideoProps } from "./Video";

export const Root: React.FC = () => (
  <>
    {PARTES.map((p) => (
      <Composition
        key={p.id}
        id={p.id}
        component={VideoParte as React.FC<VideoProps>}
        durationInFrames={(DURACION_GUION + DURACION_CIERRE) * FPS}
        fps={FPS}
        width={1080}
        height={1920}
        defaultProps={{ parte: p, audio: null }}
      />
    ))}
  </>
);
