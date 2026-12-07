import React from "react";
import { Composition } from "remotion";
import { HartfordCircusShort, HARTFORD_FRAMES } from "./videos/hartford/Bridge";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="HartfordCircusShort" component={HartfordCircusShort} durationInFrames={HARTFORD_FRAMES} fps={30} width={1080} height={1920} />
  </>
);
