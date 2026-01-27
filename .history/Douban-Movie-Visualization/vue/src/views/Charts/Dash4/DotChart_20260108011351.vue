<template>
  <v-chart
    style="width:100%; min-height:650px;"
    :options="chartOption"
    autoresize
  />
</template>

<script>
import {getTypeRate} from "@/api/movie";

export default {
  name: 'BaseBarChart',
  data() {
    return {
      chartOption: {},
      d1 :[],
      d2 :[],
      d3 :[],
      d4 :[],
      d5 :[],
      l1 :[]
    };
  },
  async mounted() {
    await getTypeRate().then(res => {
      this.d1 = res.data.data.datas[0]
      this.d2 = res.data.data.datas[1]
      this.d3 = res.data.data.datas[2]
      this.d4 = res.data.data.datas[3]
      this.d5 = res.data.data.datas[4]
      this.l1 = res.data.data.labels
    })
    this.chartOption = this.buildChartOption();
  },
  methods: {
    buildChartOption() {
      const option = {
        color: ['#3B82F6', '#10B981', '#F59E0B','#64748B','#EF4444'],
        legend: {
          data: this.l1,
          left: 'center',
          bottom: 10,
          textStyle:{
            fontSize: 14,
            color: '#64748B'
          }
        },
        tooltip: {
          showDelay: 0,
          formatter: (params) => {
            if (params.value.length > 1) {
              return (
                  params.seriesName +
                  ' :<br/>' +
                  params.value[0] + ' ' + this.$t('charts.year') + '<br/>' +
                  params.value[1] + ' ' + this.$t('charts.rating')
              );
            }
          },
          axisPointer: {
            show: true,
            type: 'cross',
            lineStyle: {
              type: 'dashed',
              width: 1
            }
          }
        },
        xAxis: {
          scale: true,
          axisLine: {
            lineStyle: {
              color: '#94A3B8',
            },
          },
          splitLine: {
            lineStyle: {
              color: '#F1F5F9'
            }
          }
        },
        yAxis: {
          scale: true,
          axisLine: {
            lineStyle: {
              color: '#94A3B8',
            },
          },
          splitLine: {
            lineStyle: {
              color: '#F1F5F9'
            }
          }
        },
        series: [
          {
            name : this.l1[0],
            symbolSize: 12,
            emphasis: { focus: 'series' },
            markArea: {
              silent: true,
              itemStyle: {
                color: 'transparent',
                borderWidth: 1,
                borderType: 'dashed'
              },
              data: [
                [
                  {
                    name: this.$t('charts.ratingRange'),
                    xAxis: 'min',
                    yAxis: 'min'
                  },
                  {
                    xAxis: 'max',
                    yAxis: 'max'
                  }
                ]
              ]
            },
            data: this.d1,
            type: 'scatter'
          },
          {
            name : this.l1[1],
            symbolSize: 12,
            data: this.d2,
            type: 'scatter',
            emphasis: { focus: 'series' },
          },
          {
            name : this.l1[2],
            symbolSize: 12,
            data: this.d3,
            type: 'scatter',
            emphasis: { focus: 'series' },
          },
          {
            name : this.l1[3],
            symbolSize: 12,
            data: this.d4,
            type: 'scatter',
            emphasis: { focus: 'series' },
          },
          {
            name : this.l1[4],
            symbolSize: 12,
            data: this.d5,
            type: 'scatter',
            emphasis: { focus: 'series' },
          }
        ],
      };
      return option;
    },
  },
};
</script>
