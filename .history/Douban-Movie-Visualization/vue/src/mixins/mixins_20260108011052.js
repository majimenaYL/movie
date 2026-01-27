import {mapState} from "vuex";

let mixin =  {
  data: ()=>({
    appName : 'Movie Data Insights',
    appIcon : 'douban'
  }),
  created() {
  },
  mounted() {},
  methods: {
    serverImg(url){
      return "http://localhost:8080/file/download/" + url
    }
  },
  // Mapping global state
  computed: {
    ...mapState(['uid','avatar','phone']),
  },
};
export default mixin;
