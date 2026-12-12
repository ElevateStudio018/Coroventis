import { DaylightRevealHero } from "@/components/ui/daylight-reveal-hero";

const base = import.meta.env.BASE_URL;

export default function App() {
  return (
    <DaylightRevealHero
      bareImage={`${base}img/bare.jpg`}
      floweringImage={`${base}img/flowering.jpg`}
      headline={["See beyond", "the angio-", "gram."]}
      ctaLabel="Explore the method"
    />
  );
}
