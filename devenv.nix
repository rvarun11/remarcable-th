{ pkgs, ... }:

let
  # An uncommon port, so the server does not collide with other local projects.
  port = "8742";
in
{
  # Python comes from nixpkgs' binary cache; requirements.txt is the single
  # dependency list shared with the direct setup.
  languages.python = {
    enable = true;
    package = pkgs.python313;
    venv = {
      enable = true;
      requirements = ./requirements.txt;
    };
  };

  # `devenv up`: apply migrations, load the fixtures, then start the development server.
  processes.web.exec = "python manage.py migrate && python manage.py loaddata fixtures && exec python manage.py runserver ${port}";

  enterShell = ''
    echo "Run 'devenv up' to serve http://localhost:${port}"
  '';
}
