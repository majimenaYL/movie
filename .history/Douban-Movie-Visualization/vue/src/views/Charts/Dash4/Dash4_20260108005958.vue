<template>
  <v-container
      grid-list-lg
      pa-0
      class="dashboard-container pa-8"
  >
    <v-layout wrap>
      <v-flex xs12>
        <v-basic-card
            :title="$t('dash4.title')"
            toolbar-height="64"
        >
          <template slot="card-content">
            <div class="chart-wrapper pa-4">
              <dot-chart/>
            </div>
          </template>
        </v-basic-card>
      </v-flex>
    </v-layout>
  </v-container>
</template>

<script>
import DotChart from "./DotChart";

export default {
  name: 'Dash4',
  components: {
    DotChart
  },
};
</script>

<style scoped>
.dashboard-container {
  background-color: #F8FAFC;
  min-height: 100vh;
}

.chart-wrapper {
  background-color: #FFFFFF;
  border-radius: 12px;
}

/* Override VBasicCard if needed for consistency */
.v-card {
  border-radius: 20px !important;
  border: 1px solid #E2E8F0 !important;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1) !important;
  transition: all 0.3s ease;
}

.v-card:hover {
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1) !important;
}
</style>
