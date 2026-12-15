const path = require('path');
const {PyodidePlugin} = require("@pyodide/webpack-plugin");

module.exports = {
  webpack: {
    plugins: {
      add: [
        new PyodidePlugin(),
      ]
    },
    // Output to ./course (instead of ./build)
    configure: (webpackConfig, {env, paths}) => {
      paths.appBuild = webpackConfig.output.path = path.resolve('course');
      return webpackConfig;
    },
  },
  devServer: {
    allowedHosts: 'all',
    host: '0.0.0.0',
    port: 3000,
    client: {
      webSocketURL: 'auto://0.0.0.0:0/ws',
    },
  },
};
