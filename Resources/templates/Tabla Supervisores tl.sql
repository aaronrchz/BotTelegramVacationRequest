USE [GLSYS_WatchDog]
GO

/****** Object:  Table [dbo].[GLSYS_Supervisores_tl]    Script Date: 26/10/2022 03:08:47 p. m. ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE TABLE [dbo].[GLSYS_Supervisores_tl](
	[id_supervisor] [int] NOT NULL,
	[Activo] [bit] NOT NULL,
 CONSTRAINT [PK_GLSYS_Supervisores_tl] PRIMARY KEY CLUSTERED 
(
	[id_supervisor] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO

