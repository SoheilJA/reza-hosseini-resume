<script setup>
import HeroSection from "@/components/sections/HeroSection.vue";
import AboutSection from "@/components/sections/AboutSection.vue";
import EducationSection from "@/components/sections/EducationSection.vue";
import CoursesSection from "@/components/sections/CoursesSection.vue";
import ExperienceSection from "@/components/sections/ExperienceSection.vue";
import PublicationsSection from "@/components/sections/PublicationsSection.vue";
import ProjectsSection from "@/components/sections/ProjectsSection.vue";
import SkillsSection from "@/components/sections/SkillsSection.vue";
import CertificatesSection from "@/components/sections/CertificatesSection.vue";
import { useI18n } from "@/lib/i18n";

const { t } = useI18n();
// موقت: تا وقتی بخش تماس ساخته نشده
const pending = ["contact"];
</script>

<template>
  <HeroSection />
  <AboutSection />
  <EducationSection />
  <CoursesSection />
  <ExperienceSection />
  <PublicationsSection />
  <ProjectsSection />
  <SkillsSection />
  <CertificatesSection />

  <section
    v-for="id in pending"
    :id="id"
    :key="id"
    class="mx-auto min-h-[40vh] max-w-6xl px-4 py-20"
  >
    <h2 class="text-3xl font-bold">{{ t("nav." + id) }}</h2>
  </section>
</template>
